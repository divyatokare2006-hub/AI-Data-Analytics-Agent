# 📊 AI Data Analytics Agent

An AI-powered sales analytics project built using Python, Pandas, Matplotlib, Streamlit, and Ollama (Llama 3.2). It analyzes sales data, generates visualizations, provides business insights, and allows users to ask questions about their data using natural language.

## 🚀 Project Overview

The AI Data Analytics Agent helps users understand sales performance through automated analysis and an interactive dashboard.

It provides two ways to explore sales data:

1. **Command-Line Interface:** Analyze sales data and ask questions through the terminal.
2. **Streamlit Dashboard:** Explore sales data using interactive filters, KPI metrics, charts, and AI-powered question answering.

## ✨ Features

### 📈 Sales Data Analysis
- Calculate total revenue and quantity sold.
- Identify best-selling products.
- Find the highest-revenue products.
- Analyze regional and category performance.
- Calculate average product price.
- Track monthly revenue trends.

### 📊 Interactive Dashboard
- Interactive filters for Product, Category, and Region.
- KPI cards displaying key sales metrics.
- Sales data visualization using Matplotlib.
- View filtered sales records.
- Download filtered sales data as a CSV file.

### 🤖 AI-Powered Question Answering
- Ask natural-language questions about sales data.
- Get answers to predefined analytical queries.
- Use Ollama with Llama 3.2 for general questions.
- Generate business insights and recommendations.

### 📄 Report Generation
- Generate a full sales report.
- Download reports as text files.
- Generate charts for sales analysis.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| LangChain Ollama | Integration with local AI model |
| Llama 3.2 | Natural-language question answering |
| Git & GitHub | Version control and project hosting |

## 📁 Project Structure

```text
AI-Data-Analytics-Agent/
│
├── agent.py
├── data_analyzer.py
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── dashboard.py
│   └── sales_data.csv
│
├── output/
│   ├── full_sales_report.txt
│   ├── quantity_by_product.png
│   └── revenue_by_region.png
│
└── outputs/
    └── charts/
        ├── monthly_revenue.png
        ├── product_revenue.png
        └── region_revenue.png
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/divyatokare2006-hub/AI-Data-Analytics-Agent.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Data-Analytics-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and Set Up Ollama

Install Ollama separately from:

https://ollama.com/

Download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running before using the AI-powered features.

## ▶️ How to Run

### Option 1: Streamlit Dashboard

Run the following command from the project root:

```bash
streamlit run data/dashboard.py
```

The dashboard will open in your web browser.

### Option 2: Command-Line Analytics Agent

```bash
python agent.py
```

Enter your sales-related questions in the terminal.

### Option 3: Basic Sales Data Analysis

```bash
python data_analyzer.py
```

This script performs sales analysis and generates charts.

## 📂 Dataset Information

The project uses a sample sales dataset named `sales_data.csv`.

It contains the following columns:

| Column | Description |
|---|---|
| Date | Date of the transaction |
| Product | Product name |
| Category | Product category |
| Region | Sales region |
| Quantity | Units sold |
| Price | Price per unit |

The revenue is calculated using:

**Revenue = Quantity × Price**

The included dataset contains 10 sample records and is intended for demonstration and testing.

## 🧠 How AI Integration Works

The project uses LangChain Ollama to connect with the locally running Llama 3.2 model.

- Common analytical questions are answered using predefined Python calculations.
- Other questions are sent to the local language model along with a dataset summary and a limited data sample.
- The model is instructed to avoid inventing figures and to acknowledge when the available information is insufficient.

## 📊 Sample Outputs

The project generates visualizations such as:

- Revenue by Product
- Revenue by Region
- Monthly Revenue Trend
- Quantity Sold by Product

Generated charts and a sample sales report are included in the repository.

## 🔮 Future Improvements

- Support for larger datasets.
- More advanced natural-language query handling.
- Additional data visualization options.
- Improved data validation and error handling.
- Support for more file formats.
- Enhanced AI-generated business insights.

## 👩‍💻 Author

**Divya Tokare**

BSc Information Technology Student

GitHub: https://github.com/divyatokare2006-hub

---

⭐ If you find this project useful, consider giving the repository a star!