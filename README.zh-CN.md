<p align="center"><a href="README.md">Bahasa Indonesia</a> · <a href="README.en.md">English</a> · <strong>简体中文</strong></p>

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
  <img alt="实验项目" src="https://img.shields.io/badge/project-Computer%20Vision%20Lab-0C4A6E?style=flat-square">
  <img alt="10 segmentation techniques" src="https://img.shields.io/badge/segmentation%20techniques-10-0284C7?style=flat-square">
  <a href="https://github.com/Hauzlyyy/segmentasi-citra-digital/actions/workflows/ci.yml"><img alt="Repository checks" src="https://github.com/Hauzlyyy/segmentasi-citra-digital/actions/workflows/ci.yml/badge.svg?branch=main"></a>
</p>

## 项目简介

图像分割将图像划分为对象、背景或具有相似特征的区域。本实验展示如何利用强度、颜色、边界和像素邻近关系提取对象。通过掩膜和中间步骤图组，可以观察光照、噪声和参数选择对结果的影响。

## 项目概览

| 指标 | 数量或内容 |
| --- | --- |
| 项目脚本 | 13 |
| 程序读取的测试图像 | 3 |
| 附加参考图像 | 1 |
| 原始输出图像 | 29 |
| 已记录的技术 | 10 |
| 编程语言 | Python |
| 直接依赖 | OpenCV, NumPy, Matplotlib, scikit-image |

三张测试输入分别是合成图像、木槿花照片和一张有两只幼猫的照片。[Segmentasi Citra.jpeg](Segmentasi%20Citra.jpeg) 是独立的视觉参考，程序不会读取它。输出包括掩膜、中间步骤图组和最终图像。

### 补充练习 · 罐盖检测

打开[检测笔记本](inspeksi-tutup-kaleng/inspeksi_tutup_kaleng.ipynb)，测量罐盖边缘的变形和表面污渍的占比。请自行准备三张 JPG、JPEG、PNG 或 WebP 格式的照片。正文中的示例数据来自校准照片，表格和图表则根据你提供的照片重新生成。

- **Colab** — 选择 **Runtime → Run all**，然后一次上传三张照片。
- **本地运行** — 安装项目依赖后，运行 `python -m pip install jupyterlab pandas`。将三张照片放在笔记本所在的目录中，启动 `jupyter lab` 并运行所有单元格。

## 分割方法

阈值分割是一类技术，全局 Otsu 与自适应高斯阈值法分别计数。边缘检测、轮廓检测和多边形掩膜是 `Tugas_2.py` 流程中的不同步骤。

- **全局 Otsu 阈值法.** 通过最大化类间方差选择单一强度阈值。前景与背景强度分离明显时效果较好，但阴影与渐变可能让单一阈值失效。 代码 [`Tugas_1.py`](Tugas_1.py) · [示例](hasil/01_mask_otsu.png).
- **自适应高斯阈值法.** 利用高斯加权的局部窗口为每个像素计算阈值。适合光照不均的图像，结果受到窗口大小和偏移量的影响。 代码 [`Tugas_1.py`](Tugas_1.py) · [示例](hasil/01_mask_adaptif.png).
- **Canny 边缘检测.** 在高斯平滑后找出强度变化明显的位置。适合寻找清晰边界，但低对比度或过高的阈值可能使边缘断开。 代码 [`Tugas_2.py`](Tugas_2.py) · [`soal2.py`](soal2.py) · [示例](hasil/02_tepi_dan_kontur.png).
- **轮廓检测.** 在二值图像中追踪边界。实验选取包含指定点的多边形轮廓，或面积最大的花朵外轮廓。可用于测量与形状提取，但边缘缺口可能导致轮廓错误。 代码 [`Tugas_2.py`](Tugas_2.py) · [`soal2.py`](soal2.py) · [示例](hasil/latihan2_02_kontur.png).
- **多边形掩膜.** 填充选定的多边形轮廓生成二值掩膜。能够提取轮廓内部区域，准确度取决于轮廓检测结果。 代码 [`Tugas_2.py`](Tugas_2.py) · [示例](hasil/02_mask_poligon.png).
- **区域生长.** 通过八邻域，将强度接近当前区域平均值的像素从种子点加入区域。能够保持区域连通，但种子位置或容差不合适时可能出现外溢或提前停止。 代码 [`Tugas_3.py`](Tugas_3.py) · [示例](hasil/03_region_growing.png).
- **K 均值聚类.** 在 CIELAB 空间把像素分成四类，用于颜色量化与目标颜色选择。能够概括调色板，但未考虑像素位置，结果受聚类数和颜色相似程度影响。 代码 [`Tugas_4.py`](Tugas_4.py) · [`soal3.py`](soal3.py) · [示例](hasil/latihan2_03_kmeans.png).
- **分水岭分割.** 从距离变换得到的标记生长区域，分离相接触的圆形或幼猫。适合查找相邻对象的边界，但标记不当会导致过分割或欠分割。 代码 [`Tugas_5.py`](Tugas_5.py) · [`soal5.py`](soal5.py) · [示例](hasil/latihan2_05_watershed.png).
- **HSV 颜色分割.** 选取两个红色色相区间，再用开运算与闭运算清理花瓣掩膜。目标颜色明显时便于调节，光照变化或其他红色物体会影响结果。 代码 [`soal1.py`](soal1.py) · [示例](hasil/latihan2_01_kelopak.png).
- **GrabCut.** 从初始矩形框迭代估计前景与背景，再闭合掩膜中的小缺口。适合简单颜色阈值难以区分的场景，结果取决于初始框与前景、背景的颜色相似度。 代码 [`soal4.py`](soal4.py) · [示例](hasil/latihan2_04_grabcut.png).

## 图像处理流程

```mermaid
flowchart TD
    A["输入图像"] --> B["按需预处理"]
    B --> C["分割方法"]
    C --> D["掩膜、轮廓或标签"]
    D --> E["按需后处理"]
    E --> F["掩膜、图组或最终结果"]
```

预处理可包括颜色空间转换或高斯模糊。练习按需进行形态学操作、轮廓填充和边界叠加。某些练习会在最终分割前先处理边缘或中间掩膜。

## 分割结果画廊

### 合成图像 · 分水岭

基于距离的标记将相接触的圆形分开。图组显示算法使用的裁剪区域。

**原始图像 · 分割掩膜**

<p>
  <a href="citra_uji_segmentasi.png"><img src="citra_uji_segmentasi.png" width="376" alt="原始图像 — 原始合成测试图像"></a>
  <a href="hasil/05_garis_pemisah.png"><img src="hasil/05_garis_pemisah.png" width="376" alt="分割掩膜 — 分界线掩膜"></a>
</p>

**处理图像 · 最终结果**

<p>
  <a href="hasil/05_watershed.png"><img src="hasil/05_watershed.png" width="376" alt="处理图像 — 分水岭处理图组"></a>
  <a href="hasil/05_hasil_watershed.png"><img src="hasil/05_hasil_watershed.png" width="376" alt="最终结果 — 圆形上的红色分界线"></a>
</p>

另见 [Otsu 与自适应阈值](hasil/01_ambang_batas.png) · [边缘与轮廓](hasil/02_tepi_dan_kontur.png) · [区域生长](hasil/03_region_growing.png) · [K 均值](hasil/04_kmeans_warna.png).

### 木槿花 · HSV

两个红色色相范围配合形态学操作生成花瓣掩膜。图组比较掩膜清理前后的效果。

**原始图像 · 分割掩膜**

<p>
  <a href="Citra_Bunga.jpg"><img src="Citra_Bunga.jpg" width="376" alt="原始图像 — 原始木槿花照片"></a>
  <a href="hasil/latihan2_01_mask_hsv.png"><img src="hasil/latihan2_01_mask_hsv.png" width="376" alt="分割掩膜 — 花瓣二值掩膜"></a>
</p>

**处理图像 · 最终结果**

<p>
  <a href="hasil/latihan2_01_hsv.png"><img src="hasil/latihan2_01_hsv.png" width="376" alt="处理图像 — HSV 和形态学操作步骤"></a>
  <a href="hasil/latihan2_01_kelopak.png"><img src="hasil/latihan2_01_kelopak.png" width="376" alt="最终结果 — 提取的红色花瓣"></a>
</p>

另见 [花朵与叶片裁剪图](hasil/latihan2_02_potongan_bunga_daun.png) · [K 均值量化](hasil/latihan2_03_kuantisasi.png).

### 两只幼猫 · GrabCut 与分水岭

GrabCut 提取两只幼猫，分水岭在所得掩膜上分开左右两个区域。

**原始图像 · 分割掩膜**

<p>
  <a href="Citra_Hewan.jpg"><img src="Citra_Hewan.jpg" width="376" alt="原始图像 — 两只幼猫的原始照片"></a>
  <a href="hasil/latihan2_04_mask_kucing.png"><img src="hasil/latihan2_04_mask_kucing.png" width="376" alt="分割掩膜 — 两只幼猫的 GrabCut 掩膜"></a>
</p>

**处理图像 · 最终结果**

<p>
  <a href="hasil/latihan2_05_watershed.png"><img src="hasil/latihan2_05_watershed.png" width="376" alt="处理图像 — 分水岭距离图、标记及标签"></a>
  <a href="hasil/latihan2_05_garis_merah.png"><img src="hasil/latihan2_05_garis_merah.png" width="376" alt="最终结果 — 带红色分界线的照片"></a>
</p>

另见 [GrabCut 提取结果](hasil/latihan2_04_siluet_kucing.png) · [左侧幼猫掩膜](hasil/latihan2_05_mask_kucing_kiri.png) · [右侧幼猫掩膜](hasil/latihan2_05_mask_kucing_kanan.png).

## 技术与库

| 库 | 用途 |
| --- | --- |
| [OpenCV](https://opencv.org/) | 图像运算、掩膜、轮廓、聚类及预览窗口。 |
| [NumPy](https://numpy.org/) | 像素表示、数组运算和合成图像生成。 |
| [Matplotlib](https://matplotlib.org/) | 制作并保存对比图组。 |
| [scikit-image](https://scikit-image.org/) | 用于相接触圆形的分水岭分割。 |

Git 与 GitHub 用于版本管理、发布及自动检查。

## 项目结构

```text
segmentasi-citra-digital/
├── .github/workflows/ci.yml    GitHub Actions 检查流程
├── assets/                    横幅和社交预览图
│   ├── banners/
│   └── social-preview.jpg
├── docs/portfolio.json        三种语言的作品集元数据
├── hasil/                     29 张原始输出图像
├── inspeksi-tutup-kaleng/     罐盖检测笔记本
├── tests/                     测试和原始图像校验和
├── *.py                       13 个实验和工具脚本
├── *.jpg, *.jpeg, *.png        3 张测试图像和 1 张参考图像
├── README.md
├── README.en.md
├── README.zh-CN.md
├── requirements.txt
└── .gitignore
```

## 安装与运行

请使用 Python 3.11 或更新版本及 Git。以下命令均从项目目录执行。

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

### 安装依赖并运行示例

```bash
python -m pip install -r requirements.txt
python Tugas_1.py
python soal1.py
```

`Tugas_1.py` 至 `Tugas_5.py` 使用合成图像。`soal1.py` 至 `soal3.py` 使用花朵照片，`soal4.py` 与 `soal5.py` 使用幼猫照片。`Latihan_Segmentasi_Bunga_dan_Hewan.py` 展示输入图组。如需重新生成合成输入图像，可运行 `python Latihan_Praktikum_Segmentasi_Citra_Digital.py`。

请在支持 OpenCV 图形界面的桌面环境中运行示例。按任意键或关闭窗口后继续。运行脚本会重写 `hasil/` 中对应的输出文件。以下测试命令可以无界面运行所有示例，同时保留 Git 跟踪的图像。

### 无界面测试

```bash
python -m unittest discover -s tests -v
```

## 应用示例

分割技术可用于辅助物体检测、医学图像分析、自动驾驶感知、农业监测、工业质检、背景去除及其他计算机视觉系统。本项目使用随附的图像演示基础技术。

## 作者

**Ega Maulana Arda Saputra** · [Hauzlyyy](https://github.com/Hauzlyyy)

- **大学** Universitas Teknologi Yogyakarta
- **专业** 信息学
- **研究兴趣** 人工智能、机器学习、数据科学、计算机视觉与软件工程
- **作品集** [ega-portfolio.netlify.app](https://ega-portfolio.netlify.app/)
- [三种语言的项目元数据](docs/portfolio.json) · [Social preview](assets/social-preview.jpg)

<p align="center">
  <img src="assets/banners/segmentation-footer.svg" width="1200" alt="Developed by Ega Maulana Arda Saputra. Learning, Building, and Exploring Computer Vision.">
</p>
