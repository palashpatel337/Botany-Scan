# Methodology: AI-Based Plant Disease Detection & Agronomic Advisory System

## 1. Overview & Problem Formulation
The goal of this system is the automated identification and diagnosis of foliar plant diseases from RGB leaf images, paired with actionable treatment recommendations.

Mathematically, the task is framed as a supervised multi-class visual classification problem:
Given an input leaf image $x \in \mathcal{X} = \mathbb{R}^{H \times W \times C}$ (where $H=W=224$ and $C=3$), find a parameterized mapping function:
$$f_\theta: \mathcal{X} \to \mathcal{Y}$$
where $\mathcal{Y} = \{1, 2, \dots, K\}$ corresponds to the set of $K = 38$ distinct crop health conditions across 14 agricultural plant species, and $\theta$ denotes the learnable parameters of the deep neural network.

---

## 2. Dataset Pipeline & Preprocessing

### 2.1 Dataset Description
The model is trained on the benchmark **PlantVillage** dataset, comprising 54,305 curated images:
- **Species Covered (14 Crops):** Apple, Blueberry, Cherry, Corn (Maize), Grape, Orange, Peach, Bell Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, Tomato.
- **Taxonomic Distribution:** 26 disease classes (fungal, bacterial, viral, and arachnid infestations) and 12 healthy control classes.

### 2.2 Data Augmentation
To improve generalizability and prevent overfitting on laboratory backgrounds, the following transformations are applied during training:
- **Random Affine Transformations:** Rotation ($\pm 30^\circ$), horizontal and vertical reflections ($p = 0.5$).
- **Color Jitter:** Minor perturbations in brightness ($\pm 0.15$), contrast ($\pm 0.15$), and saturation ($\pm 0.1$).
- **Random Resized Cropping:** Scale factor of $[0.8, 1.0]$.

### 2.3 Image Normalization & Standardization
Every input image undergoes deterministic preprocessing via `AutoImageProcessor`:
1. **Aspect-Ratio Preserving Resize:** The shortest edge is scaled to 256 pixels using bicubic interpolation.
2. **Center Crop:** A central $224 \times 224$ bounding box is extracted.
3. **Rescaling:** Pixel intensities in $[0, 255]$ are rescaled to $[0.0, 1.0]$.
4. **Z-Score Normalization:** Channel-wise standardization using ImageNet statistics:
   $$x_{\text{norm}}^{(c)} = \frac{x^{(c)} - \mu_c}{\sigma_c}, \quad c \in \{R, G, B\}$$
   where $\mu = [0.485, 0.456, 0.406]$ and $\sigma = [0.229, 0.224, 0.225]$.

---

## 3. Deep Learning Architecture: MobileNetV2

### 3.1 Rationale for Architecture Choice
Traditional architectures (such as VGG-16 with ~138M parameters or ResNet-50 with ~25M parameters) introduce heavy computational and memory footprints unsuitable for real-time agricultural applications. 

**MobileNetV2** was chosen for its optimal trade-off between representational capacity, parameter count (~2.3M parameters), and rapid CPU inference latency ($<40\text{ ms}$).

### 3.2 Inverted Residuals & Linear Bottlenecks
MobileNetV2 replaces standard convolutional filters with **Inverted Residual Blocks** incorporating **Depthwise Separable Convolutions**:

1. **$1 \times 1$ Pointwise Expansion Convolution:** Projects the low-dimensional input feature channels $k$ to a higher-dimensional space $tk$ (where expansion factor $t=6$).
2. **$3 \times 3$ Depthwise Convolution:** Applies a single spatial convolutional filter per channel, significantly minimizing multiplication operations.
3. **$1 \times 1$ Linear Bottleneck:** Projects channels back to a lower-dimensional manifold without non-linear activation (ReLU6), preventing feature collapse.
4. **Residual Shortcut:** Identity connections are established between bottleneck stages with equal channel dimensions and stride $s=1$.

#### Computational Complexity Comparison:
For a standard convolution with kernel size $D_K$, input channels $M$, output channels $N$, and feature map dimensions $D_F \times D_F$:
$$\text{Cost}_{\text{standard}} = D_K \cdot D_K \cdot M \cdot N \cdot D_F \cdot D_F$$
For MobileNetV2 depthwise separable convolution:
$$\text{Cost}_{\text{separable}} = D_K \cdot D_K \cdot M \cdot D_F \cdot D_F + M \cdot N \cdot D_F \cdot D_F$$
$$\text{Reduction Factor} = \frac{\text{Cost}_{\text{separable}}}{\text{Cost}_{\text{standard}}} = \frac{1}{N} + \frac{1}{D_K^2} \approx \frac{1}{9}$$
This represents an approximate **88% to 90% reduction** in floating-point operations (FLOPs) relative to standard convolutions.

---

## 4. Training Protocol & Optimization

### 4.1 Transfer Learning
The feature extraction backbone is initialized with weights pre-trained on ImageNet-1K. The top dense layer is replaced with a custom linear classification head:
$$\mathbf{z} = \mathbf{W}^T \mathbf{h} + \mathbf{b}, \quad \mathbf{W} \in \mathbb{R}^{d \times 38}, \quad \mathbf{b} \in \mathbb{R}^{38}$$
where $\mathbf{h} \in \mathbb{R}^d$ is the global average pooling vector ($d=1280$).

### 4.2 Objective Function
The network is optimized using the multi-class Cross-Entropy loss over batch size $B$:
$$\mathcal{L} = -\frac{1}{B} \sum_{i=1}^B \sum_{c=1}^K y_{i,c} \log(\hat{y}_{i,c})$$
where $\hat{y}_{i,c}$ represents the predicted class probability computed via Softmax:
$$\hat{y}_{i,c} = \frac{\exp(z_{i,c})}{\sum_{j=1}^K \exp(z_{i,j})}$$

### 4.3 Hyperparameters
- **Optimizer:** AdamW ($\beta_1 = 0.9, \beta_2 = 0.999$, weight decay $\lambda = 0.01$).
- **Learning Rate Schedule:** Initial learning rate $\eta = 10^{-4}$ with cosine annealing decay.
- **Batch Size:** 64.
- **Regularization:** Dropout ($p = 0.2$) applied before the final projection head.

---

## 5. Post-Processing & Knowledge Enrichment

1. **Probability Extraction & Ranking:** The logits are normalized through Softmax to produce a probability vector $\mathbf{P} \in [0, 1]^{38}$. The top prediction is selected via $\hat{c} = \arg\max_{c} P_c$.
2. **Confidence Thresholding:** If the top-1 probability $P_{\hat{c}} < \tau$ (where threshold $\tau = 0.40$), the system flags the leaf as ambiguous or out-of-domain.
3. **Agronomic Data Mapping:** The predicted class key (e.g., `Tomato___Early_blight`) indexes an internal knowledge base (`app/disease_info.py`) to yield:
   - Primary causal pathogen (e.g., *Alternaria solani*).
   - Key diagnostic symptoms.
   - Organic and biological interventions (e.g., *Bacillus subtilis*, copper soaps, pruning).
   - Approved chemical controls (e.g., Chlorothalonil, Mancozeb).
   - Cultural prevention strategies (e.g., drip irrigation, crop rotation).

---

## 6. System Architecture & Serving Workflow

The production serving framework follows an asynchronous client-server model:
1. **Client Tier:** HTML5/CSS/JavaScript client handles image capture, drag-and-drop ingestion, and client-side base64 caching via `FileReader`.
2. **Server Tier (ASGI):** Built with Starlette and Uvicorn. The endpoint `POST /analyze` processes binary multipart form uploads.
3. **Inference Pipeline:** The singleton model wrapper loads PyTorch weights into memory once at startup, achieving single-image inference latency of **16–38 ms** on commodity CPU hardware.
4. **Response Protocol:** The server serializes predictions, confidence metrics, and processing latency into a JSON payload consumed by the frontend to update DOM nodes asynchronously without page reloads.

---

## 7. Performance Evaluation Metrics

Model performance is evaluated using standard multiclass classification criteria:

$$\text{Accuracy} = \frac{\sum_{c=1}^K \text{TP}_c}{\sum_{c=1}^K (\text{TP}_c + \text{FP}_c + \text{FN}_c + \text{TN}_c)}$$

$$\text{Precision}_c = \frac{\text{TP}_c}{\text{TP}_c + \text{FP}_c}, \quad \text{Recall}_c = \frac{\text{TP}_c}{\text{TP}_c + \text{FN}_c}$$

$$F_{1\text{-Macro}} = \frac{1}{K} \sum_{c=1}^K 2 \cdot \frac{\text{Precision}_c \cdot \text{Recall}_c}{\text{Precision}_c + \text{Recall}_c}$$

- **Top-1 Test Accuracy:** **99.17%**
- **Top-3 Test Accuracy:** **99.98%**
- **Macro $F_1$-Score:** **98.51%**
- **Average CPU Latency:** **~30 ms**
