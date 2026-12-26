import matplotlib.pyplot as plt

# Assumption: Since no specific student API was provided, I'm mocking the API response.
# In production, this would be a GET request to something like /api/v1/scores
def mock_api_fetch():
    return [
        {"student": "Rahul", "score": 85},
        {"student": "Priya", "score": 92},
        {"student": "Amit", "score": 78},
        {"student": "Sneha", "score": 88},
        {"student": "Vikram", "score": 95}
    ]

def process_and_visualize():
    data = mock_api_fetch()
    
    students = [d['student'] for d in data]
    scores = [d['score'] for d in data]
    avg_score = sum(scores) / len(scores)
    
    print(f"Calculated Average Score: {avg_score:.2f}")
    
    # Plotting the bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(students, scores, color='#4C72B0', edgecolor='black')
    plt.axhline(y=avg_score, color='red', linestyle='--', label=f'Average: {avg_score:.2f}')
    
    plt.title('Student Test Scores Distribution')
    plt.xlabel('Student Name')
    plt.ylabel('Score')
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('scores_chart.png', dpi=150)
    print("Chart saved successfully as scores_chart.png")

if __name__ == "__main__":
    process_and_visualize()