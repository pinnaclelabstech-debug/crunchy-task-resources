# AI Engineer — datasets by variant digit

Your digit is the last digit of your enrolment reference. All of these download in one line and run on free Colab.

## T1 · Hand-built network (NumPy, then PyTorch)

| Digit | Dataset | Load with | Task |
|---|---|---|---|
| 0 | MNIST | `torchvision.datasets.MNIST` | 10-class digits |
| 1 | Fashion-MNIST | `torchvision.datasets.FashionMNIST` | 10-class clothing |
| 2 | Kuzushiji-MNIST | `torchvision.datasets.KMNIST` | 10-class Japanese characters |
| 3 | EMNIST Letters | `torchvision.datasets.EMNIST(split="letters")` | 26-class letters |
| 4 | sklearn digits (8×8) | `sklearn.datasets.load_digits` | 10-class, tiny and fast |
| 5 | Breast cancer (Wisconsin) | `sklearn.datasets.load_breast_cancer` | Binary. Use sigmoid + BCE. |
| 6 | California housing | `sklearn.datasets.fetch_california_housing` | Regression. Use MSE. Scale your inputs. |
| 7 | QMNIST | `torchvision.datasets.QMNIST` | 10-class digits, different test set |
| 8 | Covertype (use 50,000 rows) | `sklearn.datasets.fetch_covtype` | 7-class forest cover |
| 9 | USPS digits (16×16) | `torchvision.datasets.USPS` | 10-class digits |

For the image sets, flatten to a vector. This task is about the maths, not convolutions. A 20,000-row subset is plenty for the NumPy version.

## T2 · CNN, Grad-CAM and an adversarial example

| Digit | Dataset | Load with | Notes |
|---|---|---|---|
| 0 | CIFAR-10 | `torchvision.datasets.CIFAR10` | 32×32. Upsample to 224 for a pretrained backbone. |
| 1 | SVHN | `torchvision.datasets.SVHN` | House numbers from Street View, with real clutter |
| 2 | STL-10 | `torchvision.datasets.STL10` | 96×96, small labelled set |
| 3 | Oxford-IIIT Pet | `torchvision.datasets.OxfordIIITPet` | Backgrounds give Grad-CAM a lot to say |
| 4 | Flowers-102 | `torchvision.datasets.Flowers102` | Very few images per class |
| 5 | GTSRB traffic signs | `torchvision.datasets.GTSRB` | Lighting and blur noise |
| 6 | EuroSAT | `torchvision.datasets.EuroSAT` | Satellite tiles |
| 7 | DTD textures | `torchvision.datasets.DTD` | Texture, not objects: watch what Grad-CAM picks |
| 8 | FGVC-Aircraft (family level) | `torchvision.datasets.FGVCAircraft(annotation_level="family")` | Fine-grained, with watermarks in some images |
| 9 | CIFAR-100 | `torchvision.datasets.CIFAR100` | 100 classes. Report on a 10-class subset if compute is tight. |

The card asks for "a dataset with real-world noise". Every one of these qualifies. Don't swap yours for a cleaner one.

## T3 · RAG

Your own document set, as the card says. It must be at least 100 documents you're allowed to use: your college's public syllabus PDFs, a government scheme's public FAQs, an open-source project's docs, Wikipedia pages on one topic, or RBI circulars. Nothing private or personal.
