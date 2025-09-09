# 🖼️ Pencil_Sketch using OpenCV  

A simple project that converts images into pencil sketches using **Python**, **NumPy**, and **OpenCV**. This demonstrates fundamental image processing techniques like grayscale conversion, Gaussian blur, and image inversion.  

---

## 🚀 Features  
- Convert any image into a **pencil_sketch**  
- Uses **OpenCV + NumPy** for image processing  
- Lightweight and easy to run  
- Beginner-friendly  

---

## 📂 Project Structure  
```
├── pencil_sketch.py     # Main Python script
├── requirements.txt     # Dependencies
├── .gitignore           # Ignored files/folders
├── sample.jpg           # Sample input image
├── output_sketch.jpg    # Example sketch output
└── README.md            # Documentation
```

---

## ⚙️ Requirements  
Install all dependencies using:  
```bash
pip install -r requirements.txt
```

**requirements.txt** contains:  
```
matplotlib==3.9.0
numpy==1.26.4
opencv-python==4.10.0.84
```

---

## ▶️ Usage  
1. Clone the repository:  
```bash
git clone https://github.com/your-username/pencil-sketch.git
cd pencil-sketch
```

2. Run the script:  
```bash
python pencil_sketch.py
```

3. The output sketch will be saved in the project folder.  

---

## 🧩 How It Works  
1. Convert the image to **grayscale**  
2. Invert the grayscale image  
3. Apply **Gaussian Blur** to smoothen the inverted image  
4. Invert the blurred image  
5. Divide the grayscale image by the inverted blurred image to create the **sketch effect**  

---

## 📸 Example Output  

**Input:**  
<img src="ganpati.png" width="300">  

**Output (Sketch):**  
<img src="ganpati_sketch.jpg" width="300">  

---

## 📌 Future Improvements  
- Add a GUI for image upload  
- Support batch processing for multiple images  
- Allow users to adjust sketch intensity  

---

## 🤝 Contributing  
Contributions are welcome! Fork this repo, make improvements, and submit a pull request.  

---

## 📜 License  
This project is licensed under the **MIT License** – free to use, modify, and distribute.  
