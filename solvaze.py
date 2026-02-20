import streamlit as st
import cv2
import numpy as np
from collections import deque
from PIL import Image
import fitz
import time
from streamlit_drawable_canvas import st_canvas

st.set_page_config(page_title="Solvaze", layout="wide")

st.title("🧩 Solvaze")

uploaded_file = st.file_uploader(
    "Upload Maze (PNG / JPG / PDF)",
    type=["png", "jpg", "jpeg", "pdf"]
)

# ---------------- PDF TO IMAGE ----------------
def pdf_to_image(pdf_file):
    pdf = fitz.open(stream=pdf_file.read(), filetype="pdf")
    page = pdf.load_page(0)
    pix = page.get_pixmap()
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    return np.array(img)

# ---------------- STRONG PREPROCESSING ----------------
def preprocess(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Strong threshold (works for grey background mazes)
    _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)

    # Invert so path becomes white
    thresh = cv2.bitwise_not(thresh)

    # Clean noise
    kernel = np.ones((3,3), np.uint8)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

    return thresh

# ---------------- BFS SOLVER ----------------
def bfs(maze, start, end):
    rows, cols = maze.shape
    queue = deque([start])
    visited = {start}
    parent = {}

    while queue:
        x, y = queue.popleft()

        if (x, y) == end:
            break

        for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] > 200 and (nx,ny) not in visited:
                    queue.append((nx,ny))
                    visited.add((nx,ny))
                    parent[(nx,ny)] = (x,y)

    # Reconstruct path
    path = []
    cur = end

    if cur not in parent:
        return []

    while cur != start:
        path.append(cur)
        cur = parent[cur]

    path.append(start)
    path.reverse()

    return path

# ---------------- MAIN ----------------
if uploaded_file:

    if uploaded_file.type == "application/pdf":
        img = pdf_to_image(uploaded_file)
    else:
        img = np.array(Image.open(uploaded_file))

    st.subheader("Click START point (first) and END point (second)")

    canvas = st_canvas(
        background_image=Image.fromarray(img),
        height=img.shape[0],
        width=img.shape[1],
        drawing_mode="point",
        key="canvas",
    )

    if canvas.json_data is not None:
        objects = canvas.json_data["objects"]

        if len(objects) >= 2:

            start = (int(objects[0]["top"]), int(objects[0]["left"]))
            end   = (int(objects[1]["top"]), int(objects[1]["left"]))

            st.success(f"Start: {start} | End: {end}")

            if st.button("🚀 Start Solving"):

                thresh = preprocess(img)

                path = bfs(thresh, start, end)

                if len(path) == 0:
                    st.error("❌ No path found. Make sure you clicked inside white path.")
                else:
                    result = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)

                    frame = st.empty()

                    for x,y in path:
                        result[x,y] = [0,255,255]  # neon yellow
                        frame.image(result, channels="BGR")
                        time.sleep(0.002)

                    st.success("✅ Maze Solved Successfully!")

                    final_img = cv2.imencode(".png", result)[1].tobytes()

                    st.download_button(
                        "⬇ Download Solved Maze",
                        data=final_img,
                        file_name="solvaze_result.png",
                        mime="image/png"
                    )

        else:
            st.info("Please click TWO points: START then END.")