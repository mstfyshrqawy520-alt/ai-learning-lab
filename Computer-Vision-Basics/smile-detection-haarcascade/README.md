<h1 align="center">😊 Real-Time Smile Detection</h1>
<h3 align="center">Face & Smile Detection using OpenCV Haar Cascades</h3>

<hr/>

<h2>🚀 Project Overview</h2>
<p>
This project implements a real-time smile detection system 
using OpenCV Haar Cascade classifiers.
</p>

<p>
The system detects:
</p>

<ul>
<li>🟢 Face (Frontal Face Detection)</li>
<li>🔴 Smile (Within detected face region)</li>
</ul>

<hr/>

<h2>🧠 Detection Pipeline</h2>

<ul>
<li>Video capture from webcam</li>
<li>Convert frame to grayscale</li>
<li>Detect face using haarcascade_frontalface_default.xml</li>
<li>Within face region, detect smile using haarcascade_smile.xml</li>
<li>Draw bounding boxes for visualization</li>
</ul>

<hr/>

<h2>📸 Sample Output</h2>

<p align="center">
  <img src="screenshot.png" width="500">
</p>

<hr/>

<h2>📂 Project Structure</h2>

<pre>
real-time-smile-detection-opencv/
│
├── smileDetector.py
├── haarcascade_frontalface_default.xml
├── haarcascade_smile.xml
├── haarcascade_eye.xml
├── screenshot.png
├── README.md
└── requirements.txt
</pre>

<hr/>

<h2>⚙️ How to Run</h2>

<h3>1️⃣ Install Requirements</h3>

<pre>
pip install -r requirements.txt
</pre>

<h3>2️⃣ Run Smile Detector</h3>

<pre>
python smileDetector.py
</pre>

Press <b>q</b> to exit.

<hr/>

<h2>🛠 Requirements</h2>

<pre>
opencv-contrib-python
numpy
</pre>

<hr/>

<h2>💡 Engineering Highlights</h2>

<ul>
<li>Real-time webcam processing</li>
<li>Hierarchical object detection (Face → Smile)</li>
<li>Efficient classical CV implementation</li>
<li>Live visualization with bounding boxes</li>
</ul>

<hr/>

<h2>🔮 Future Improvements</h2>

<ul>
<li>Upgrade to deep learning-based emotion detection</li>
<li>Add smile confidence score</li>
<li>Save captured smiling images</li>
<li>Add FPS counter</li>
</ul>

<hr/>

<div align="center">
<h3>👨‍💻 Developed by Mostafa Sharqawy</h3>
<p>AI Engineer | Computer Vision | Deep Learning</p>
</div>
