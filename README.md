💻 LaptopPrice-AI: Advanced Regression System for Market Valuation

APPLICATION LINK (Streamlit-Hugging Face): 

https://huggingface.co/spaces/zeynepptkn/Laptop-price-Predictor-AI

https://github.com/ZeynepTekin-DS/Laptop-price-Predictor-AI

PROJECT SUMMARY
🧠 This study is an AI-powered valuation system developed to provide transparency and precision in the electronics secondary market. By analyzing technical hardware specifications, brand positioning, and component performance metrics, the project predicts the market price of laptops with high precision, enabling both sellers and buyers to make data-driven decisions.

METHODS USED
Gradient Boosting & Ensemble Strategy: 🏆 Instead of relying on a single regressor, the system evaluated multiple architectures. The XGBRegressor emerged as the superior engine, achieving an R-Squared of 0.8596, effectively explaining nearly 86% of price variance.

Diagnostic Evaluation: 📊 Model performance was validated through rigorous statistical plots. The Residuals Density analysis showed a near-perfect normal distribution, while Actual vs. Predicted scatter plots confirmed strong linearity across all price segments.

Memory Optimization & Joblib: ⚖️ To ensure seamless cloud deployment, the model and feature metadata were encapsulated using joblib serialization. This "metadata packaging" strategy eliminates feature alignment errors during real-time inference.

DATA PREPROCESSING & FEATURE ENGINEERING
Strategic Feature Engineering: 🧬 Hardware specifications were transformed into high-impact model inputs. The system specifically analyzes the hierarchical influence of CPUs (e.g., Xeon vs. Celeron) and GPUs, converting technical specs into economic indicators.

Encoding & Scaling: 🛠️ Categorical variables such as Brand (Company), Type, and OS were transformed using One-Hot Encoding. This allows the model to quantify the "brand premium" and "hardware tier" impact on the final valuation.

KEY RESULTS
High-Precision Forecasting: 📈 The system achieved a Mean Absolute Error (MAE) of approximately 9244 TL, demonstrating its ability to track complex market fluctuations and capture high-dimensional pricing patterns.

Market Logic Internalization: 📉 Feature Importance analysis confirms that the model successfully "learned" the industry's economic hierarchy. Premium components like Intel Xeon and Ryzen processors show the highest positive coefficients, while entry-level Atom/Celeron series act as primary drivers for price reduction.

NOTES
Interactive Streamlit Dashboard: 🎨 The interface provides an intuitive user experience where users can select hardware parameters via dropdowns and sliders, receiving a scientific price estimation within seconds.

Production-Ready Deployment: ☁️ The final product is hosted on Hugging Face Spaces, utilizing a robust Python backend to transform raw technical data into actionable financial insights.

Prepared By: Zeynep Tekin
