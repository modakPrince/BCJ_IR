from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# Function to train the model
def train_model(training_data, training_labels):
    # Create a simple SVM model (Support Vector Machine)
    model = SVC(kernel='linear')
    
    # Train the model with our data
    model.fit(training_data, training_labels)
    
    return model

# Function to make predictions
def make_predictions(model, test_data):
    # Get prediction scores from the model
    prediction_scores = model.decision_function(test_data)
    
    return prediction_scores

# Main program starts here
if __name__ == "__main__":
    # Step 1: Create fake data for testing (100 samples, 20 features each)
    data, labels = make_classification(n_samples=100, n_features=20, n_classes=2, random_state=42)

    # Step 2: Split data into training (80%) and testing (20%) sets
    train_data, test_data, train_labels, test_labels = train_test_split(data, labels, test_size=0.2, random_state=42)

    # Step 3: Normalize the data (make all values on similar scale)
    normalizer = StandardScaler()
    train_data_normalized = normalizer.fit_transform(train_data)
    test_data_normalized = normalizer.transform(test_data)

    # Step 4: Train our model
    trained_model = train_model(train_data_normalized, train_labels)

    # Step 5: Make predictions on test data
    prediction_scores = make_predictions(trained_model, test_data_normalized)

    # Step 6: Convert scores to actual predictions (0 or 1)
    predicted_labels = (prediction_scores > 0).astype(int)
    
    # Step 7: Calculate how accurate our predictions are
    accuracy = accuracy_score(test_labels, predicted_labels)
    print("Accuracy:", accuracy)