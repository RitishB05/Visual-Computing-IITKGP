import os
import shutil

structure = {
    "01-OpenCV-Basics": {
        "files": ["OpenCV_Basics_Tutorial.py", "OpenCV_Basics_Tutorial.ipynb"],
        "title": "OpenCV Fundamentals & Bit-Plane Slicing",
        "desc": "Foundational image processing techniques using OpenCV.",
        "details": [
            "Color Space Analysis: Conversions between BGR, RGB, HSV, and YUV.",
            "Bit-Plane Slicing: Extracting individual bit planes to analyze image information density.",
            "Intensity Transformations: Adjusting brightness and contrast via Power Law (Gamma) transformations."
        ]
    },
    "02-Feature-Extraction-Spatial": {
        "files": ["Image_Exposure_and_Sobel_Operators.py", "Image_Exposure_and_Sobel_Operators.ipynb"],
        "title": "Spatial Filtering & Edge Detection",
        "desc": "Implementation of spatial domain filters and gradient-based operators.",
        "details": [
            "Edge Detection: Implementing Sobel Operators to compute image gradients.",
            "Spatial Enhancement: Using kernels for blurring and sharpening images.",
            "Exposure Correction: Contrast stretching and histogram-based enhancements."
        ]
    },
    "03-Frequency-Domain-Analysis": {
        "files": ["Frequency_Domain_Analysis_DFT.py", "Frequency_Domain_Analysis_DFT.ipynb"],
        "title": "Fourier Analysis & Watermarking",
        "desc": "Deep dive into the frequency domain using Discrete Fourier Transforms.",
        "details": [
            "DFT from Scratch: Implementation of 1D and 2D DFT/IDFT without using built-in library functions.",
            "Hybrid Images: Combining low-frequency components of one image with high-frequency components of another.",
            "Frequency-Domain Watermarking: Embedding watermarks in the mid-band magnitude spectrum to ensure imperceptibility."
        ]
    },
    "04-Classical-Computer-Vision": {
        "files": ["Hough_Transform_and_Texture_Classification.py", "Hough_Transform_and_Texture_Classification.ipynb"],
        "title": "Object Detection & Texture Analysis",
        "desc": "Advanced feature extraction using classical geometric and statistical methods.",
        "details": [
            "Hough Transform: Detecting lines by mapping edge points into the parameter (rho, theta) space.",
            "GLCM Texture Analysis: Computing Contrast, Dissimilarity, Homogeneity, and Energy features for land-cover classification.",
            "SVM Classification: Training a Support Vector Machine on extracted GLCM features for automated image categorization."
        ]
    },
    "05-Deep-Learning-Segmentation": {
        "files": ["Semantic_Segmentation_UNet_PyTorch.py", "Semantic_Segmentation_UNet_PyTorch.ipynb"],
        "title": "Semantic Segmentation with UNet",
        "desc": "End-to-end Deep Learning pipeline for pixel-level image masking.",
        "details": [
            "Architecture: Implementation of the UNet encoder-decoder architecture with skip connections in PyTorch.",
            "Optimization: Use of Binary Cross Entropy (BCE) loss and Adam optimizer for training.",
            "Evaluation Metrics: Performance assessment using the Jaccard Index (Intersection over Union - IoU).",
            "Augmentation: Utilizing the Albumentations library for robust data preprocessing."
        ]
    }
}

for folder, data in structure.items():
    os.makedirs(folder, exist_ok=True)
    for file_name in data['files']:
        if os.path.exists(file_name):
            shutil.move(file_name, os.path.join(folder, file_name))

    with open(os.path.join(folder, "README.md"), "w") as f:
        f.write(f"# {data['title']}\n\n")
        f.write(f"## Overview\n{data['desc']}\n\n")
        f.write("## Key Features\n")
        for detail in data['details']:
            f.write(f"- {detail}\n")
        f.write("\n## Technologies Used\n")
        f.write("- Python, NumPy, OpenCV, Matplotlib, PyTorch (Lab 05)\n")

with open("README.md", "w") as f:
    f.write("# Visual Computing Portfolio\n")
    f.write("### IIT Kharagpur | M.Tech AI\n\n")
    f.write("This repository documents advanced implementations in Visual Computing.\n\n")
    f.write("## Table of Contents\n")
    for folder in sorted(structure.keys()):
        f.write(f"- [{structure[folder]['title']}](./{folder})\n")

print("Advanced READMEs generated successfully!")
