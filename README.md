📸 Image Processing Projects – OpenCV & Python

A collection of practical image processing exercises using OpenCV, NumPy, and Matplotlib.
This repository includes several training projects (TP1, TP2, TP3) covering fundamental and intermediate image manipulation techniques.

🧰 Technologies Used

Python 3.x

OpenCV (cv2)

NumPy

Matplotlib

📂 Project Structure
├── alex.png
├── lena.jpg
├── lena_noise.jpg
├── Tp_Tai1.py         # TP1 – Basic image processing
├── Tp_tai2.py         # TP2 – Arithmetic, histogram, thresholding
├── Tp_Tai3.py         # TP3 – Filtering & convolution
└── README.md

🧪 Practicals Overview
📘 TP1 – Basic Image Processing

This TP covers fundamental operations used in image processing.

✔️ Included Operations

Load, display, and convert images (grayscale, RGB)

Channel separation (R, G, B)

Compute grayscale manually using luminance formula
Gray = 0.299R + 0.587G + 0.114B

Subsampling (downsampling an image)

Quantization with different values of K

Basic visualization using OpenCV and Matplotlib

📎 Topics practiced

Pixel manipulation

Histograms

Grayscale intensity processing

📘 TP2 – Arithmetic, Logic & Thresholding

This TP introduces pixel-level transformations and contrast manipulation.

✔️ Arithmetic & Logical Operations

Image addition & subtraction

Brightness shifting (translation)

Logical AND with masks

✔️ Histogram & Contrast

Manual histogram computation

Negative image transformation

Contrast stretching (min-max normalization)

✔️ Thresholding

Manual thresholding

Otsu’s automatic thresholding

Binary image creation

📎 Topics practiced

Histogram analysis

Dynamic range adjustment

Logical filtering

Threshold segmentation

📘 TP3 – Filtering & Convolution

This TP focuses on smoothing, noise removal and convolution-based processing.

✔️ Mean & Median Filters

Applied with multiple kernel sizes:

3×3

5×5

7×7

11×11

✔️ Custom Convolution Kernels

Using cv2.filter2D() with user-defined kernels (edge detection, directional filters…).

✔️ Manual Convolution

Two versions implemented:

Without padding

With padding (same size output)

✔️ Gaussian Filtering

Manual Gaussian kernel generation

Comparison of different sizes (3, 5, 7) and sigmas (0.5, 1.0, 2.0)

📎 Topics practiced

Noise reduction

Kernel convolution

Edge detection foundations

Gaussian smoothing

🚀 Getting Started
1️⃣ Install Dependencies
pip install opencv-python numpy matplotlib

2️⃣ Run any TP script
python Tp_Tai1.py
python Tp_tai2.py
python Tp_Tai3.py

📘 Useful References

OpenCV Documentation — https://docs.opencv.org

NumPy Documentation — https://numpy.org/doc

Matplotlib Documentation — https://matplotlib.org

🎓 Author

Sellami Mohamed Amine
USTHB – Image Processing Practicals
