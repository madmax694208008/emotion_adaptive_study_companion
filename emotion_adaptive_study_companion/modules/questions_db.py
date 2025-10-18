import pandas as pd

QUESTIONS_CSV = "data/questions.csv"
df = pd.read_csv(QUESTIONS_CSV)

def get_local_question(level):
    subset = df[df['level'] == level]
    if subset.empty:
        return None, None
    q_row = subset.sample(1).iloc[0]
    return q_row['question'], q_row['answer']
