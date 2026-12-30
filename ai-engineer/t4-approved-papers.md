# AI Engineer T4 — the approved paper list

Pick one. Each paper has one clear central idea, and that idea can be reproduced at toy scale on a free Colab GPU in a few hours. The "smallest honest reproduction" column is the scale we expect, not a limit.

| # | Paper | Link | The one idea to implement | Smallest honest reproduction |
|---|---|---|---|---|
| 1 | Dropout: A Simple Way to Prevent Neural Networks from Overfitting (Srivastava et al., 2014) | [JMLR](https://jmlr.org/papers/v15/srivastava14a.html) | Randomly drop units during training, rescale at test time | MLP on MNIST, with and without dropout, across 3 network sizes |
| 2 | Batch Normalization (Ioffe & Szegedy, 2015) | [arXiv:1502.03167](https://arxiv.org/abs/1502.03167) | Normalise layer inputs per mini-batch | Small CNN on CIFAR-10. Write the BN layer yourself, then compare to `nn.BatchNorm2d`. |
| 3 | Deep Residual Learning (He et al., 2015) | [arXiv:1512.03385](https://arxiv.org/abs/1512.03385) | Skip connections make deeper nets trainable | Plain vs residual nets at depths 8/20/32 on CIFAR-10, shortened schedule |
| 4 | Adam: A Method for Stochastic Optimization (Kingma & Ba, 2014) | [arXiv:1412.6980](https://arxiv.org/abs/1412.6980) | Bias-corrected adaptive moments | Implement Adam from the pseudocode. Compare with SGD and momentum on a small CNN. |
| 5 | Distilling the Knowledge in a Neural Network (Hinton et al., 2015) | [arXiv:1503.02531](https://arxiv.org/abs/1503.02531) | Train a small model on a big model's softened outputs | Teacher CNN → student MLP on MNIST or CIFAR-10, sweeping temperature |
| 6 | mixup: Beyond Empirical Risk Minimization (Zhang et al., 2017) | [arXiv:1710.09412](https://arxiv.org/abs/1710.09412) | Train on convex combinations of examples and labels | ResNet-18 on CIFAR-10, shortened. Include a label-noise experiment. |
| 7 | Improved Regularization with Cutout (DeVries & Taylor, 2017) | [arXiv:1708.04552](https://arxiv.org/abs/1708.04552) | Mask random square patches during training | CIFAR-10 with and without Cutout, sweeping patch size |
| 8 | The Lottery Ticket Hypothesis (Frankle & Carbin, 2018) | [arXiv:1803.03635](https://arxiv.org/abs/1803.03635) | Iterative magnitude pruning with rewinding to initial weights | LeNet-300-100 on MNIST, 5 pruning rounds |
| 9 | Explaining and Harnessing Adversarial Examples (Goodfellow et al., 2014) | [arXiv:1412.6572](https://arxiv.org/abs/1412.6572) | FGSM, and adversarial training as a defence | Adversarial training on MNIST. Report clean vs adversarial accuracy. Pick this only if your T2 didn't already centre on FGSM. |
| 10 | Auto-Encoding Variational Bayes (Kingma & Welling, 2013) | [arXiv:1312.6114](https://arxiv.org/abs/1312.6114) | The reparameterisation trick | VAE on MNIST, latent sizes 2 and 20, with a 2D latent plot |
| 11 | Generative Adversarial Nets (Goodfellow et al., 2014) | [arXiv:1406.2661](https://arxiv.org/abs/1406.2661) | The minimax game between generator and discriminator | MLP GAN on MNIST. Document the instability you hit. |
| 12 | Efficient Estimation of Word Representations (Mikolov et al., 2013) | [arXiv:1301.3781](https://arxiv.org/abs/1301.3781) | Skip-gram with negative sampling | Train on text8 or a Wikipedia dump subset, and evaluate on analogies |
| 13 | Attention Is All You Need (Vaswani et al., 2017) | [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) | Scaled dot-product multi-head self-attention | A 2-layer transformer on a toy task (sequence reversal or addition), not translation |
| 14 | LoRA: Low-Rank Adaptation (Hu et al., 2021) | [arXiv:2106.09685](https://arxiv.org/abs/2106.09685) | Freeze weights, train low-rank update matrices | Write the LoRA layer yourself, fine-tune DistilBERT on a sentiment set, compare ranks 1/4/16 with full fine-tuning |
| 15 | Layer Normalization (Ba et al., 2016) | [arXiv:1607.06450](https://arxiv.org/abs/1607.06450) | Normalise across features, not the batch | Small RNN or transformer with batch sizes 2/32, LayerNorm vs BatchNorm |

## Rules

- Write the one-page summary **before** you open the official code.
- You may read the official implementation after your first attempt. Name what you changed because of it.
- Two students in the same batch can pick the same paper, but not the same paper and the same dataset.
- Want a paper that isn't here? Take it if you can say its central idea in one sentence and test it on a free Colab GPU. Put that sentence, and why you chose it over the list, at the top of your summary.
