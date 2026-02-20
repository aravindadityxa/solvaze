Solvaze – Image-Based Maze Solver
Overview

Solvaze is a computer vision–based web application that solves maze puzzles directly from images. The system allows users to upload a maze in JPG, PNG, or PDF format, manually select start and end points, and compute the shortest path using graph traversal algorithms. The solution is visualized through real-time animation and can be downloaded as an output image.

The application is built using Python, OpenCV, and Streamlit.

Features

Upload maze images in JPG, PNG, or PDF format

Interactive selection of start and end points

Robust image preprocessing for accurate maze extraction

Shortest path computation using Breadth-First Search (BFS)

Real-time path animation

Downloadable solved maze image

Browser-based interface (no desktop GUI required)

Technology Stack

Python 3.x

Streamlit – Web application framework

OpenCV – Image processing

NumPy – Matrix and array operations

PyMuPDF – PDF to image conversion

streamlit-drawable-canvas – Interactive point selection

Breadth-First Search (BFS) – Shortest path algorithm

System Workflow

The user uploads a maze image (JPG, PNG, or PDF).

The image is converted to grayscale and processed using thresholding techniques.

The maze structure is extracted as a binary image.

The user selects start and end points interactively.

The BFS algorithm computes the shortest valid path.

The path is rendered with real-time animation.

The final solved maze can be downloaded.

Installation

Clone the repository and install dependencies:

pip install -r requirements.txt
Running the Application
streamlit run solvaze.py

Then open the browser at:

http://localhost:8501
Project Structure
Solvaze/
│
├── solvaze.py
├── requirements.txt
└── README.md
Applications

Computer vision demonstrations

Algorithm visualization

Academic projects and research

Hackathons and technical competitions

Portfolio projects for software engineering roles

Future Enhancements

Implementation of A* search algorithm

Automatic detection of maze entry and exit points

Performance analytics and timing metrics

Export of solving animation as video

Cloud deployment with public access

Authors

Aravind Adityaa M
Derrick Nathaniel D
Deekshit R
Charan Sai B
