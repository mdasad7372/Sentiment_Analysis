Sentiment Analysis using Fine-Tuned Hugging Face Model & Streamlit UI

This project demonstrates an end-to-end Sentiment Analysis system built using a fine-tuned Hugging Face Transformer model, integrated with a clean and interactive Streamlit web application.
It allows users to input text and get instant sentiment predictions (Positive / Negative / Neutral).


🚀 Features

🔧 Fine-tuned Transformer model from Hugging Face

🧹 Complete data preprocessing, tokenization & cleaning

📊 Model evaluation (accuracy, precision, recall, F1-score)

💻 Streamlit UI for real-time sentiment prediction

🎯 Supports custom text input

📦 End-to-end workflow: training → saving model → deployment


🛠️ Tech Stack

Python

Transformers (Hugging Face)

PyTorch / TensorFlow (based on your model)

Streamlit

Pandas, NumPy

scikit-learn

📂 Project Structure

├── data/
│   ├── train.csv
│   ├── test.csv
├── model/
│   ├── config.json
│   ├── pytorch_model.bin
│   └── tokenizer/
├── app.py               # Streamlit UI
├── train.py             # Fine-tuning script
├── requirements.txt
├── README.md
└── utils/
    ├── preprocess.py
    └── inference.py

    Clone the repository
git clone https://github.com/your-username/sentiment-analysis-huggingface.git
cd sentiment-analysis-huggingface

2️⃣ Create and activate environment
pip install -r requirements.txt

3️⃣ Run Streamlit App
streamlit run app.py

🧠 Model Details

Pre-trained model: [Model Name from Hugging Face]

Fine-tuned on: your dataset name

Task: Sentiment Classification

Labels: Positive, Negative, Neutral


🖥️ Streamlit Web App

✔️ Real-time sentiment prediction
✔️ Clean UI
✔️ Instant feedback

You can run it locally or deploy it on Streamlit Cloud, Hugging Face Spaces, or Render.


📜 License

This project is licensed under the MIT License.


