import pandas as pd
import matplotlib.pyplot as plt

def generate_dashboard():
    df = pd.read_csv("behavior_log.csv")

    plt.figure()
    plt.plot(df["trust_score"])
    plt.title("Trust Score Over Time")
    plt.xlabel("Exam Submissions")
    plt.ylabel("Trust Score")

    plt.savefig("static/trust_chart.png")
    plt.close()
