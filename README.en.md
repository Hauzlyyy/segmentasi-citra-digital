<p align="center"><a href="README.md">Bahasa Indonesia</a> · <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<h1 align="center">
  <img src="assets/banners/segmentation-header.svg" width="1200" alt="DIGITAL IMAGE SEGMENTATION">
</h1>

<p align="center"><strong>Computer Vision • Digital Image Processing • Python</strong></p>

<p align="center">A collection of digital image segmentation implementations using classical computer vision and image processing techniques.</p>

<p align="center">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3.11%2B-0284C7?logo=python&logoColor=white&amp;style=flat-square"></a>
  <a href="https://opencv.org/"><img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-0284C7?logo=opencv&logoColor=white&amp;style=flat-square"></a>
  <a href="https://numpy.org/"><img alt="NumPy" src="https://img.shields.io/badge/NumPy-0284C7?logo=numpy&logoColor=white&amp;style=flat-square"></a>
  <a href="https://matplotlib.org/"><img alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-0284C7?style=flat-square"></a>
  <a href="https://scikit-image.org/"><img alt="scikit-image" src="https://img.shields.io/badge/scikit--image-0284C7?style=flat-square"></a>
</p>

<p align="center">
  <img alt="Lab project" src="https://img.shields.io/badge/project-Computer%20Vision%20Lab-0C4A6E?style=flat-square">
  <img alt="10 segmentation techniques" src="https://img.shields.io/badge/segmentation%20techniques-10-0284C7?style=flat-square">
  <a href="https://github.com/Hauzlyyy/segmentasi-citra-digital/actions/workflows/ci.yml"><img alt="Repository checks" src="https://github.com/Hauzlyyy/segmentasi-citra-digital/actions/workflows/ci.yml/badge.svg?branch=main"></a>
</p>

## About the project

Segmentation divides an image into regions representing objects, background, or areas with similar properties. This lab project shows how intensity, color, boundaries, and pixel proximity can isolate objects. Masks and intermediate panels show how lighting, noise, and parameter choices affect the exercises.

## Project overview

| Metric | Inventory |
| --- | --- |
| Project scripts | 13 |
| Test images loaded by the programs | 3 |
| Additional reference image | 1 |
| Original output images | 29 |
| Documented techniques | 10 |
| Language | Python |
| Direct dependencies | OpenCV, NumPy, Matplotlib, scikit-image |

The three test inputs are one synthetic image, one hibiscus photograph, and one photograph of two kittens. [Segmentasi Citra.jpeg](Segmentasi%20Citra.jpeg) is an additional visual reference outside the scripts’ input set. Outputs include masks, intermediate panels, and final images.

### Extra exercise · Can lid inspection

Open the [inspection notebook](inspeksi-tutup-kaleng/inspeksi_tutup_kaleng.ipynb) to measure rim deformation and surface stains. Prepare exactly three photos of your own in JPG, JPEG, PNG or WebP format. The text describes calibration photos. Tables and plots use your inputs.

- **Colab** — select **Runtime → Run all** and upload all three photos together.
- **Local** — after installing the project dependencies, run `python -m pip install jupyterlab pandas`. Place the photos next to the notebook, start `jupyter lab` and run all cells.

## Segmentation methods

Thresholding is a family of techniques. Global Otsu and adaptive Gaussian thresholding are counted separately. Edge detection, contour detection, and polygon masking are distinct steps in the `Tugas_2.py` pipeline.

- **Global Otsu thresholding.** Selects a single intensity threshold that maximizes between-class variance. It is useful when foreground and background intensities are well separated. Shadows and gradients can make a single threshold ineffective. Code [`Tugas_1.py`](Tugas_1.py) · [Example](hasil/01_mask_otsu.png).
- **Adaptive Gaussian thresholding.** Computes a threshold for each pixel from a Gaussian-weighted local window. It handles uneven lighting but depends on the block size and offset. Code [`Tugas_1.py`](Tugas_1.py) · [Example](hasil/01_mask_adaptif.png).
- **Canny edge detection.** Finds sharp intensity changes after Gaussian smoothing. It locates crisp boundaries but may leave gaps at low-contrast edges or with high thresholds. Code [`Tugas_2.py`](Tugas_2.py) · [`soal2.py`](soal2.py) · [Example](hasil/02_tepi_dan_kontur.png).
- **Contour detection.** Traces boundaries in a binary image. The exercises select the polygon enclosing a given point or the flower’s largest outer contour. Contours support measurement and shape extraction, but gaps in edges can produce incorrect outlines. Code [`Tugas_2.py`](Tugas_2.py) · [`soal2.py`](soal2.py) · [Example](hasil/latihan2_02_kontur.png).
- **Polygon masking.** Fills the selected polygon contour to create a binary mask. It isolates the enclosed region, with accuracy limited by the detected contour. Code [`Tugas_2.py`](Tugas_2.py) · [Example](hasil/02_mask_poligon.png).
- **Region growing.** Expands a seed through eight-connected neighbors whose intensities are close to the running regional mean. It preserves connected regions but can leak or stop early with unsuitable seeds or tolerances. Code [`Tugas_3.py`](Tugas_3.py) · [Example](hasil/03_region_growing.png).
- **K-means clustering.** Groups pixels into four CIELAB clusters for color quantization and target-color selection. It summarizes the palette, but the cluster count and small color differences affect the result because pixel positions are excluded. Code [`Tugas_4.py`](Tugas_4.py) · [`soal3.py`](soal3.py) · [Example](hasil/latihan2_03_kmeans.png).
- **Watershed segmentation.** Grows regions from distance-transform markers to separate touching circles or kittens. It locates boundaries between adjacent objects but can over- or under-segment when markers are poorly placed. Code [`Tugas_5.py`](Tugas_5.py) · [`soal5.py`](soal5.py) · [Example](hasil/latihan2_05_watershed.png).
- **HSV color segmentation.** Selects two red hue ranges, then applies opening and closing to refine the petal mask. It is straightforward to tune for distinctive colors. Lighting changes and nearby red objects can affect the mask. Code [`soal1.py`](soal1.py) · [Example](hasil/latihan2_01_kelopak.png).
- **GrabCut.** Iteratively estimates foreground and background from a bounding rectangle, then closes small gaps in the mask. It helps when a simple color threshold is insufficient. Results depend on the initial rectangle and foreground–background color similarity. Code [`soal4.py`](soal4.py) · [Example](hasil/latihan2_04_grabcut.png).

## Image processing workflow

```mermaid
flowchart TD
    A["Input image"] --> B["Preprocessing when needed"]
    B --> C["Segmentation method"]
    C --> D["Mask, contours, or labels"]
    D --> E["Post-processing when needed"]
    E --> F["Mask, panel, or final result"]
```

Preprocessing may include color conversion or Gaussian blur. The exercises use morphology, contour filling, and boundary overlays where applicable. Some apply morphology to edges or intermediate masks before the final segmentation.

## Segmentation results gallery

### Synthetic image · Watershed

Distance-based markers separate the touching circles. The panel shows the crop used by the algorithm.

**Original image · Segmentation mask**

<p>
  <a href="citra_uji_segmentasi.png"><img src="citra_uji_segmentasi.png" width="376" alt="Original image — Original synthetic test image"></a>
  <a href="hasil/05_garis_pemisah.png"><img src="hasil/05_garis_pemisah.png" width="376" alt="Segmentation mask — Separation-line mask"></a>
</p>

**Processed image · Final result**

<p>
  <a href="hasil/05_watershed.png"><img src="hasil/05_watershed.png" width="376" alt="Processed image — Watershed processing panel"></a>
  <a href="hasil/05_hasil_watershed.png"><img src="hasil/05_hasil_watershed.png" width="376" alt="Final result — Red separation line on the circles"></a>
</p>

Also see [Otsu and adaptive thresholding](hasil/01_ambang_batas.png) · [Edges and contours](hasil/02_tepi_dan_kontur.png) · [Region growing](hasil/03_region_growing.png) · [K-means](hasil/04_kmeans_warna.png).

### Hibiscus · HSV

Two red hue ranges and morphology produce a petal mask. The panel compares the mask before and after cleanup.

**Original image · Segmentation mask**

<p>
  <a href="Citra_Bunga.jpg"><img src="Citra_Bunga.jpg" width="376" alt="Original image — Original hibiscus photograph"></a>
  <a href="hasil/latihan2_01_mask_hsv.png"><img src="hasil/latihan2_01_mask_hsv.png" width="376" alt="Segmentation mask — Binary petal mask"></a>
</p>

**Processed image · Final result**

<p>
  <a href="hasil/latihan2_01_hsv.png"><img src="hasil/latihan2_01_hsv.png" width="376" alt="Processed image — HSV and morphology stages"></a>
  <a href="hasil/latihan2_01_kelopak.png"><img src="hasil/latihan2_01_kelopak.png" width="376" alt="Final result — Isolated red petals"></a>
</p>

Also see [Flower and leaf crop](hasil/latihan2_02_potongan_bunga_daun.png) · [K-means quantization](hasil/latihan2_03_kuantisasi.png).

### Two kittens · GrabCut and watershed

GrabCut isolates both kittens. Watershed uses the resulting mask to distinguish the left and right regions.

**Original image · Segmentation mask**

<p>
  <a href="Citra_Hewan.jpg"><img src="Citra_Hewan.jpg" width="376" alt="Original image — Original photograph of both kittens"></a>
  <a href="hasil/latihan2_04_mask_kucing.png"><img src="hasil/latihan2_04_mask_kucing.png" width="376" alt="Segmentation mask — GrabCut mask of both kittens"></a>
</p>

**Processed image · Final result**

<p>
  <a href="hasil/latihan2_05_watershed.png"><img src="hasil/latihan2_05_watershed.png" width="376" alt="Processed image — Watershed distance, markers, and labels"></a>
  <a href="hasil/latihan2_05_garis_merah.png"><img src="hasil/latihan2_05_garis_merah.png" width="376" alt="Final result — Photograph with a red separation line"></a>
</p>

Also see [GrabCut isolation](hasil/latihan2_04_siluet_kucing.png) · [Left kitten mask](hasil/latihan2_05_mask_kucing_kiri.png) · [Right kitten mask](hasil/latihan2_05_mask_kucing_kanan.png).

## Technologies and libraries

| Library | Role |
| --- | --- |
| [OpenCV](https://opencv.org/) | Image operations, masks, contours, clustering, and preview windows. |
| [NumPy](https://numpy.org/) | Pixel representation, array operations, and synthetic image generation. |
| [Matplotlib](https://matplotlib.org/) | Building and saving comparison panels. |
| [scikit-image](https://scikit-image.org/) | Watershed for the touching-circle exercise. |

Git and GitHub provide version history, publishing, and automated checks.

## Project structure

```text
segmentasi-citra-digital/
├── .github/workflows/ci.yml    GitHub Actions workflow
├── assets/                    Banners and social preview
│   ├── banners/
│   └── social-preview.jpg
├── docs/portfolio.json        Portfolio metadata in three languages
├── hasil/                     29 original output images
├── inspeksi-tutup-kaleng/     Can lid inspection notebook
├── tests/                     Tests and original image checksums
├── *.py                       13 lab and utility scripts
├── *.jpg, *.jpeg, *.png        3 test images and 1 reference image
├── README.md
├── README.en.md
├── README.zh-CN.md
├── requirements.txt
└── .gitignore
```

## Installation and usage

Use Python 3.11 or newer and Git. Run the examples from the project directory.

```bash
git clone https://github.com/Hauzlyyy/segmentasi-citra-digital.git
cd segmentasi-citra-digital
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies and run examples

```bash
python -m pip install -r requirements.txt
python Tugas_1.py
python soal1.py
```

`Tugas_1.py` through `Tugas_5.py` use the synthetic image. `soal1.py` through `soal3.py` use the flower photograph. `soal4.py` and `soal5.py` use the kitten photograph. `Latihan_Segmentasi_Bunga_dan_Hewan.py` displays the input panel. To regenerate the synthetic input, run `python Latihan_Praktikum_Segmentasi_Citra_Digital.py`.

Run the examples on a desktop with OpenCV GUI support. Press a key or close the window to continue. Running a script overwrites its corresponding output in `hasil/`. Use the test command below to run every example without a display while preserving the Git-tracked images.

### Headless tests

```bash
python -m unittest discover -s tests -v
```

## Example applications

Segmentation techniques can support object detection, medical image analysis, autonomous driving perception, agricultural monitoring, industrial quality inspection, background removal, and other computer vision systems. This project demonstrates foundational techniques on the included images.

## Author

**Ega Maulana Arda Saputra** · [Hauzlyyy](https://github.com/Hauzlyyy)

- **University** Universitas Teknologi Yogyakarta
- **Major** Informatics
- **Interests** Artificial intelligence, machine learning, data science, computer vision, and software engineering
- **Portfolio** [ega-portfolio.netlify.app](https://ega-portfolio.netlify.app/)
- [Project metadata in three languages](docs/portfolio.json) · [Social preview](assets/social-preview.jpg)

<p align="center">
  <img src="assets/banners/segmentation-footer.svg" width="1200" alt="Developed by Ega Maulana Arda Saputra. Learning, Building, and Exploring Computer Vision.">
</p>
