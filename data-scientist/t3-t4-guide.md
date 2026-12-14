# Data Scientist T3 and T4 — picking your task and your competition

Both tasks let you choose. These lists are here so you don't lose a week choosing. Anything not on them is fine too, if it meets the rules at the bottom of each section.

## T3 · Deep learning where it actually helps

Pick **one** track.

### Vision (CNN)

| Dataset | Load it with | Why it's a good T3 |
|---|---|---|
| Oxford-IIIT Pet (37 breeds) | `torchvision.datasets.OxfordIIITPet` | Small (≈7k images). From-scratch training struggles and transfer learning shines: exactly the comparison the card asks for. |
| Flowers-102 | `torchvision.datasets.Flowers102` | Only 10 training images per class. Overfitting is guaranteed, which makes for good curves to diagnose. |
| CIFAR-10 | `torchvision.datasets.CIFAR10` | Familiar and fast. Tiny 32×32 images, so upsample for a pretrained backbone and say so. |
| EuroSAT (satellite land use) | `torchvision.datasets.EuroSAT` | Real-world-looking and fast to train. Good failure analysis (river vs highway). |

Pretrained backbone: `torchvision.models.resnet18(weights="DEFAULT")` or `efficientnet_b0`.

### NLP (fine-tuned transformer)

| Dataset | Load it with | Why |
|---|---|---|
| IMDB reviews (sentiment) | `datasets.load_dataset("imdb")` | The classic baseline: TF-IDF + logistic regression is strong, so beating it is a real result. |
| AG News (4 topics) | `datasets.load_dataset("ag_news")` | Clean, fast, and the misclassifications are interesting. |
| Emotion (6 emotions) | `datasets.load_dataset("dair-ai/emotion")` | Imbalanced classes, so you can reuse T2's thinking. |

Pretrained model: `distilbert-base-uncased`. It fine-tunes on a free Colab T4 GPU in minutes on a 10–20k subset.

**Your own choice is fine if** the data is public, has a clear licence, and the classical baseline you compare against is written down before you train.

## T4 · Kaggle, played properly

Any competition that accepts late submissions works. Good choices:

| Competition | Type | Why |
|---|---|---|
| The current **Playground Series** episode | Tabular, changes monthly | Live leaderboard, synthetic data, quick iterations. Closest to the real thing. |
| Spaceship Titanic | Tabular classification | Always open, small, and CV-to-leaderboard gaps show up clearly. |
| House Prices – Advanced Regression Techniques | Tabular regression | Always open. Lots of feature engineering to try and log. |
| Digit Recognizer | Images | Always open. Only pick this if you want to reuse T3's deep learning. |

Avoid Titanic (the original): its leaderboard is full of leaked perfect scores, so CV-vs-leaderboard analysis tells you nothing.

### Rules for T4

- Your account name goes in your README, so your reviewer can see the submission history.
- Public notebooks: you may read them, and fork one only if you document every change you made on top. Copy-and-submit makes the task incomplete.
- Log every submission **before** you see its leaderboard score: write down what you changed and what you expect to happen.
