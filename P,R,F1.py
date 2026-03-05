def calculate_metrics(retrieved_set,relevant_set):
    true_positives = len(retrieved_set.intersection(relevant_set))
    false_positives = len(retrieved_set.difference(relevant_set))
    false_negatives = len(relevant_set.difference(retrieved_set))
    print("True Positives:", true_positives,
          "False Positives:", false_positives,
          "False Negatives:", false_negatives, "\n")
    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
    f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    return precision, recall, f1_score  
retrieved_set = set(["doc1","doc2","doc3"])
relevant_set = set(["doc1","doc4"])
precision, recall, f1_score = calculate_metrics(retrieved_set, relevant_set)
print(f"Precision: {precision}")
print(f"Recall: {recall}")
print(f"F1 Score: {f1_score}")