def positive_feedback_percentage(ratings):
    if not ratings:
        return 0.0
    positive = sum(1 for r in ratings if r >= 4)
    percent = (positive / len(ratings)) * 100
    return round(percent, 2)

if __name__ == "__main__":
    ratings = [5, 4, 3, 5, 2, 4, 1, 5]
    percent = positive_feedback_percentage(ratings)
    # Print with % sign and avoid trailing zeros if integer
    if percent.is_integer():
        percent_str = f"{int(percent)}%"
    else:
        percent_str = f"{percent}%"
    print("Positive Feedback:", percent_str)
    
