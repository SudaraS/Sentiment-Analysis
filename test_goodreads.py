import pytest
import subprocess

from unittest.mock import patch
from goodreads import GoodreadsScraper, ReviewProcessor

#Testing if filtering works  
def test_filter_reviews():
    scraper = GoodreadsScraper()
    reviews = [
        "This is a fantastic book that really goes into detail about...",
        "An okay book.",
        "Ce livre est en français, pas en anglais.",  # Non-English review
        "😊"
    ]
    filtered_reviews = scraper.filter_and_shorten_reviews(reviews)
    assert len(filtered_reviews) == 2  # Only the first two (English) reviews should pass
    assert "Ce livre est en français, pas en anglais." not in filtered_reviews
    assert "😊" not in filtered_reviews

#Testing if shortening reviews work
def test_shorten_reviews():
    scraper = GoodreadsScraper()
    reviews = [
        "A" * 250,  # A review longer than 200 characters
        "This is a short review."  # A review shorter than 200 characters
    ]
    shortened_reviews = scraper.filter_and_shorten_reviews(reviews)
    assert all(len(r) <= 200 for r in shortened_reviews)  # Verify all reviews are <= 200 characters
    assert shortened_reviews[0] == "A" * 200  # Check if the long review is correctly truncated
    assert shortened_reviews[1] == "This is a short review."  # Ensure short reviews remain unchanged

#Testing if the model is starting up
def test_model_command_runs():
    """Test that the model command is executed correctly."""
    # Mock the result of subprocess.run to simulate the model running
    mock_result = subprocess.CompletedProcess(
        args=["ollama", "run", "phi3:mini"],
        returncode=0,  # Simulate successful execution
        stdout="",  # Empty because we aren't testing output here
        stderr=""
    )
    
    with patch("subprocess.run", return_value=mock_result) as mock_run:
        from goodreads import ReviewProcessor  # Import your class
        processor = ReviewProcessor()
        
        # Execute the method with a placeholder prompt
        prompt = "Hello"
        processor.query_phi3(prompt)
        
        # Assert that subprocess.run was called correctly
        mock_run.assert_called_once_with(
            ["ollama", "run", "phi3:mini"], 
            input=prompt, 
            capture_output=True, 
            text=True
        )

#Test if the model gives proper sentiments
def test_model_returns_sentiment():
    """Test that the model returns correct sentiment output."""
    # Mock the result of subprocess.run with a specific sentiment response
    mock_result = subprocess.CompletedProcess(
        args=["ollama", "run", "phi3:mini"],
        returncode=0,  # Simulate successful execution
        stdout="positive\n",  # Simulated sentiment output
        stderr=""
    )
    
    with patch("subprocess.run", return_value=mock_result):
        from goodreads import ReviewProcessor  # Import your class
        processor = ReviewProcessor()
        
        # Execute the method with a test prompt
        prompt = "Today is a great day! (Classify this text as positive, negative, or neutral.)"
        result = processor.query_phi3(prompt)
        
        # Assert the output matches the mock response
        assert result == "positive"