from flask import Flask, request, render_template
import yfinance as yf
import plotly.express as px
import numpy as np

app = Flask(__name__)

@app.route("/")
def home():
    timeframe = request.args.get("timeframe","1mo")
    section = request.args.get("section","High")
    stock_choice = request.args.get("stock_choice", "^GSPC")
    stock = yf.Ticker(stock_choice)
    stock_df = stock.history(period = timeframe)
    x_arr = np.arange(len(stock_df))

    fig = px.line(x = x_arr, y = section, data_frame= stock_df, title=f"{stock_choice} - {section}")
    
    return render_template(
    "index.html",
    graph_html=fig.to_html(),
    stock_choice=stock_choice,
    timeframe=timeframe,
    section=section
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
