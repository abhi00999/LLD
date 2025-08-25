
Real-Time Fraud Detection System

Problem Statement

Design a real-time fraud detection system that processes transactions and security events (e.g., login attempts, IP changes) and flags suspicious activities. The system should be modular, scalable, and follow SOLID principles to ensure clean architecture.

The fraud detection system should support multiple detection strategies, such as:
Velocity Checks (e.g., multiple high-value transactions in a short time)
Anomaly Detection (e.g., transactions from a new country or device)
Rule-Based Checks (e.g., transactions exceeding predefined limits, blacklisted accounts)


It should allow new fraud detection rules to be added dynamically without modifying existing code. 
Rules should be configurable via a database or a configuration file, making the system extensible and adaptable to new fraud patterns.

# Functional Requirements:
✅ Process multiple event types (Implement any 2 with extensibility option to add more event types.):
Transaction Events (user ID, amount, location, device ID, etc.)
Login Events (IP address, device fingerprint, failed attempts, etc.)
Profile Changes (sudden password or email changes, linked accounts)
✅ Flag events as Fraud or Legitimate based on multiple fraud detection strategies.
✅ Support pluggable detection rules (i.e., easily add/remove fraud detection methods without modifying core logic).
✅ Allow dynamic rule updates (e.g., a new fraud rule should not require code changes).

# Non-Functional Requirements
? Fault Tolerance: The system should recover from crashes without losing transactions (Dependent on the data store layer implementation.
Would not be able to test it with in-memory implementation (stateful set).)
? Scalability: The architecture should be extensible to support additional event types and fraud models.
⚠️ Low False Positives: Minimize flagging legitimate transactions as fraud.
Expected Design Considerations
? Separation of Concerns: Core fraud detection logic should be decoupled from input processing and rule management.
? Code Reusability: Fraud detection rules should be independent, reusable components.
? Code Extensibility: Support new fraud detection techniques without modifying existing logic.
Bonus Points
? Idempotency: Ensure the system does not flag duplicate fraud events.
⚡ High Throughput: Handle thousands of transactions per second.


Entities:
Transaction
Event
FraudDetectionSystem




Additional Details for Candidates
State Management:
The system can be stateful or stateless depending on the design. If stateful, ensure that user transaction data (e.g., recent transactions) is stored for the required period (e.g., last 10 minutes).
In a stateless design, transaction data should be retrieved from an in-memory implementation with extension to plug in any data source each time an event is processed.


Test Case 1: Simple Transaction – No Fraud
Description: A basic valid transaction that should not be flagged as fraudulent.
Input:
transaction = Transaction("U123", 2000, "NY", "device1", "2023-02-01T10:00:00", [])
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: False
Explanation: The transaction amount is normal, and no velocity or location checks are violated.

Test Case 2: Velocity Check – Too Many Transactions in Short Time
Description: A user makes 5 transactions within 10 minutes, which triggers the velocity check for fraud.
Input:
previous_transactions = [
    Transaction("U123", 1000, "NY", "device1", "2023-02-01T09:55:00", []),
    Transaction("U123", 1500, "NY", "device1", "2023-02-01T09:56:00", []),
    Transaction("U123", 2000, "NY", "device1", "2023-02-01T09:57:00", []),
    Transaction("U123", 2500, "NY", "device1", "2023-02-01T09:58:00", []),
    Transaction("U123", 3000, "NY", "device1", "2023-02-01T09:59:00", []),
]
transaction = Transaction("U123", 2000, "NY", "device1", "2023-02-01T10:00:00", previous_transactions)
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: True
Explanation: The user has made 5 transactions in the last 5 minutes. The system flags this as suspicious due to the velocity check rule.

Test Case 3: Location Check – Suspicious Location
Description: A user makes a transaction from a new, unusual location (Russia, but previously from New York).
Input:
previous_transactions = [
    Transaction("U456", 1000, "NY", "device1", "2023-02-01T10:00:00", []),
]
transaction = Transaction("U456", 50000, "Russia", "device1", "2023-02-01T10:05:00", previous_transactions)
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: True
Explanation: The user made a transaction from a location in Russia, which is flagged as fraudulent since their previous transaction was from New York.


Test Case 4: Transaction with Multiple Failures
Description: A user has made multiple failed attempts and is blocked from making a successful transaction.
Input:
previous_transactions = [] --> we only have successful txns
# Assuming there is a check to track failed attempts and block after 5
failed_attempts = 5 # Simulating the user has had 5 failed attempts
transaction = Transaction("U789", 2000, "NY", "device1", "2023-02-01T10:15:00", previous_transactions)
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: True # User blocked due to previous 5 failed attempts
Explanation: The system detects that the user has attempted 5 failed transactions, and their account is blocked from making further transactions.


Test Case 5: Valid Transaction After Multiple Failures
Description: A valid transaction made by a user after several failed attempts should be blocked.
Input:
previous_transactions = []
failed_attempts = 5 # User has failed multiple times
transaction = Transaction("U789", 1000, "NY", "device1", "2023-02-01T11:00:00", previous_transactions)
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: True # Transaction blocked due to previous failed attempts
Explanation: The system should block the transaction after detecting the 5 consecutive failed attempts.


Test Case 6: No Fraud Detected with Valid Transactions
Description: A valid transaction with no fraud detected, no velocity or location violations.
Input:
previous_transactions = [
    Transaction("U123", 5000, "NY", "device1", "2023-02-01T09:50:00", []),
]
transaction = Transaction("U123", 10000, "NY", "device1", "2023-02-01T10:00:00", previous_transactions)
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: False
Explanation: The user is making a legitimate transaction within a normal location and transaction limit.


Test Case 7: New Device Check – Same Location
Description: A user tries to make a transaction from a new device but from the same location.
Input:
previous_transactions = [
    Transaction("U123", 5000, "NY", "device1", "2023-02-01T09:50:00", []),
]
transaction = Transaction("U123", 2000, "NY", "device2", "2023-02-01T10:05:00", previous_transactions)
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: True
Explanation: The system detects that the user is trying to use a new device. While the location is consistent, the new device triggers a fraud flag.


Test Case 8: Multiple Fraud Detection Rules Triggered
Description: A transaction triggers both velocity and location fraud detection rules.
Input:
previous_transactions = [
    Transaction("U123", 5000, "NY", "device1", "2023-02-01T09:50:00", []),
    Transaction("U123", 1000, "NY", "device1", "2023-02-01T09:55:00", []),
]
transaction = Transaction("U123", 100000, "Russia", "device1", "2023-02-01T09:59:00", previous_transactions)
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: True
Explanation: The user has made multiple transactions within a short period (velocity violation) and also made the transaction from an unusual location (location violation).



Test Case 9: Edge Case – Transaction Amount Below Minimum
Description: A transaction with an amount below the minimum allowed amount.
Input:
transaction = Transaction("U123", 0.5, "NY", "device1", "2023-02-01T10:00:00", [])
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: False # Should not be flagged as fraud, but considered invalid due to minimum limit
Explanation: The transaction is below the minimum limit (₹1), so it is invalid but not flagged as fraud.
Test Case 10: Edge Case – Transaction Amount Above Maximum
Description: A transaction with an amount exceeding the maximum allowed amount.
Input:
transaction = Transaction("U123", 2000000, "NY", "device1", "2023-02-01T10:00:00", [])
fraud_system = FraudDetectionSystem()
result = fraud_system.process_transaction(transaction)
Expected Output:
Fraudulent: False # Should not be flagged as fraud but considered invalid due to maximum limit

Explanation: The transaction exceeds the maximum allowed amount (₹10,00,000). The system should reject this, but it is not a fraud case.

Expectations from the candidate

You can implement the functionality in one of the programming languages (Java, Golang, Ruby, JS, or Python)
Please don’t create REST APIs or any UI for the same.
You can test the functionality using unit test cases.
The focus is on the core functionality and how it is implemented, v/s how it is presented (UI or API structure).
Please use the coding best practices ( S O L I D , D R Y , etc.) and ensure that you are writing modular & extensible code (to accommodate any future changes in functionality)

