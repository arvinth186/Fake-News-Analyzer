<h1 align="center">📰 Fake News Analyzer</h1>

<p align="center">
  <b>An end-to-end Fake News Detection system using DistilBERT, FastAPI, and Streamlit</b>
</p>

<hr/>

<h2>📌 Project Overview</h2>

<p>
The <b>Fake News Analyzer</b> is a Machine Learning application that classifies news text as
<b>Fake</b> or <b>Real</b> using a fine-tuned <b>DistilBERT</b> transformer model.
</p>

<p>
The project follows an <b>industry-standard API-first architecture</b>:
</p>

<ul>
  <li><b>FastAPI</b> serves the ML model as a REST API</li>
  <li><b>Streamlit</b> acts as the frontend UI consuming the API</li>
  <li>The ML model is trained, evaluated, and saved separately</li>
</ul>

<hr/>

<h2>🧠 Model Details</h2>

<ul>
  <li><b>Model:</b> DistilBERT (Transformer-based NLP model)</li>
  <li><b>Task:</b> Binary Classification (Fake / Real)</li>
  <li><b>Dataset:</b> WELFake Dataset</li>
  <li><b>Evaluation Metrics:</b>
    <ul>
      <li>Accuracy</li>
      <li>Precision</li>
      <li>Recall</li>
      <li>F1-score</li>
    </ul>
  </li>
</ul>

<hr/>

<h2>🏗️ Project Architecture</h2>

<pre>
User
 ↓
Streamlit Frontend
 ↓  HTTP POST (JSON)
FastAPI Backend
 ↓
DistilBERT Model
</pre>

<hr/>

<h2>📁 Project Structure</h2>

<pre>
Fake-News-Analyzer/
│
├── model/                  # Saved DistilBERT model & tokenizer
│├── config.json
│├── model.safetensors
│├── tokenizer.json
│├── tokenizer_config.json
│├── special_tokens_map.json
│└── vocab.txt
│
├── main.py                 # FastAPI backend
├── app.py                  # Streamlit frontend
├── train_news.ipynb        # Model training & evaluation notebook
├── requirements.txt
├── Dockerfile              # (Optional – for containerization)
└── README.md
</pre>

<hr/>

<h2>🚀 How to Run the Project</h2>

<h3>1️⃣ Run FastAPI Backend</h3>

<pre>
uvicorn main:app --host 0.0.0.0 --port 8000
</pre>

<p>
Open Swagger UI:
<br/>
<a href="http://localhost:8000/docs" target="_blank">
http://localhost:8000/docs
</a>
</p>

<hr/>

<h3>2️⃣ Run Streamlit Frontend</h3>

<pre>
streamlit run app.py
</pre>

<p>
Open browser:
<br/>
<a href="http://localhost:8501" target="_blank">
http://localhost:8501
</a>
</p>

<hr/>

<h2>📡 API Endpoints</h2>

<ul>
  <li><b>GET /</b> – Welcome message</li>
  <li><b>GET /health</b> – API health check</li>
  <li><b>POST /predict</b> – Predict Fake or Real news</li>
</ul>

<h3>Sample Request</h3>

<pre>
{
  "text": "Aliens landed in Chennai yesterday"
}
</pre>

<h3>Sample Response</h3>

<pre>
{
  "predicted_label": "Fake",
  "confidence": 0.97
}
</pre>

<hr/>

<h2>🎯 Key Highlights</h2>

<ul>
  <li>Transformer-based NLP model (DistilBERT)</li>
  <li>Clean separation of training, API, and UI</li>
  <li>FastAPI for scalable inference</li>
  <li>Streamlit frontend consuming REST API</li>
  <li>Ready for Docker & Cloud deployment</li>
</ul>

<hr/>

<h2>📈 Future Improvements</h2>

<ul>
  <li>Dockerize FastAPI & Streamlit</li>
  <li>Deploy on AWS EC2</li>
  <li>Add authentication & rate limiting</li>
  <li>Improve UI with charts & explanations</li>
</ul>

<hr/>

<h2>👨‍💻 Author</h2>

<p>
<b>Arvinth Athikesav</b><br/>
Machine Learning / NLP Enthusiast
</p>

<hr/>

<p align="center">
⭐ If you like this project, consider starring the repository!
</p>
