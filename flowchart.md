graph TD
  A([Start]) --> B[Input Deposit]
  B --> C[Update Savings Balance]
  C --> D{Goal Met?}
  D -- Yes --> E[Send Success Message]
  D -- No --> F{Date < 7 Days?}
  F -- Yes --> G[Send Warning Notification]
  F -- No --> H[Show Progress Bar]
  G --> I([End])
  E --> I
  H --> I