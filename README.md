What I tried to build 
For this task, I wanted to see if I could use Machine Learning to predict when a server is about to crash. Instead of just looking at one second of data at a time, I used a Sliding Window formulation. This means the AI looks at a window of the last 10 seconds of CPU usage (W=10) to guess if an incident will happen in the next 2 seconds (H=2). I chose this because real server issues usually show a pattern (like a steady rise in usage) before they actually break.

My first attempt (and why it failed)
When I first ran the model, I was really excited because I got 95.41% Accuracy. I thought I was done! But when I looked closer at the Classification Report, I saw a big problem: the Recall for incidents (Class 1) was 0.00. Basically, my model was cheating. Because server crashes are rare in my data (Imbalanced Data), the AI figured out that if it just said Everything is fine all the time, it would be right 95% of the time. It had high accuracy, but it was useless because it never actually caught a single crash. This taught me that in AI, accuracy isn't everything—it’s more important to catch the rare bad events than to be right about the normal ones.

Modeling Choices: How I fixed it
I chose the RandomForestClassifier because it’s a standard, powerful tool that handles these kinds of patterns well without needing a supercomputer to train. I had to make three key changes:
Handling the Balance: I used a setting called class_weight='balanced'. This penalizes the model more for missing an incident than for a false alarm.
Fixing the Window: I shortened the window from 30 to 10 seconds. This reduced the noise and helped the AI focus on the most recent trends.
Smart Labeling: I made sure that if a crash was happening anywhere within the look-ahead horizon, the AI counted it as a 1. This gave the model more examples to learn from.

The Final Results & Evaluation
I evaluated the model by splitting my data (80% for training, 20% for testing). After the fixes, the accuracy stayed high (96.98%), but now the metrics actually showed success:
Precision (1.00): This means whenever my model sends an alert, it is 100% right. Zero false alarms, which is great for avoiding alert fatigue.
Recall (0.29): This means it catches about 30% of all incidents. It’s a huge step up from 0%, proving the model is actually learning patterns.

Limitation: This model currently only sees 10 seconds into the past. For very slow-burning issues, I would need a much larger window or a different model type like an LSTM.

Conclusion
This project taught me that data science is more about fixing mistakes and understanding your data than just writing the code. Even though my first model looked good on paper, it didn't actually work until I balanced the classes and tuned the window sizes. Now, I have a high-precision early-warning system.