#let accent = rgb("#1E3A8A")
#let bg-gray = rgb("#F8FAFC")

#set page(paper: "presentation-4-3", margin: (x: 1.5em, y: 1em))
#set text(size: 18pt)

#align(center + horizon)[
  #text(size: 48pt, weight: "bold", accent)[Mathematics for Image Processing]
  #v(0.5em)
  #text(size: 28pt, fill: rgb("#64748B"))[From Pixels to Understanding]
  #v(2em)
  #text(size: 18pt)[TP1 - Lab Work Summary]
]

===

#heading[Images are Matrices]

#grid(columns: (1fr, 1fr), gutter: 2em,
  [
    #align(center)[
      #text(size: 24pt, fill: gray)[255 128 64]
      #text(size: 24pt, fill: gray)[64 128 255]
      #text(size: 24pt, fill: gray)[128 255 128]
      #v(0.5em)
      #text(size: 16pt)[Grayscale Image]
    ]
  ],
  [
    #text(size: 20pt)[
      - Pixel = matrix element
      - Row = vertical position
      - Column = horizontal position
      - Value = intensity (0-255)
    ]
    #v(1em)
    #text(size: 18pt, weight: "bold", fill: accent)[Image ops = Matrix ops]
  ]
)

===

#heading[Matrix Operations in Images]

#text(size: 20pt)[Core operations:]
#v(0.5em)
#grid(columns: (1fr, 1fr, 1fr), gutter: 1em,
  [
    #align(center)[#text(size: 18pt, weight: "bold")[Transpose] #text(size: 14pt)[Flip] ]
  ],
  [
    #align(center)[#text(size: 18pt, weight: "bold")[Determinant] #text(size: 14pt)[Singularity] ]
  ],
  [
    #align(center)[#text(size: 18pt, weight: "bold")[Inverse] #text(size: 14pt)[Reverse] ]
  ]
)
#v(1em)
#text(size: 20pt)[Convolution: Image × Kernel = Filtered]

===

#heading[Vector Statistics in Images]

#grid(columns: (1fr, 1fr), gutter: 2em,
  [
    #text(size: 20pt)[Statistics:] #v(0.5em) - Mean, Std Dev #v(0.3em) - Min, Max, Histogram
  ],
  [
    #text(size: 18pt, weight: "bold")[Applications:] #text(size: 16pt)[Classification #v(0.3em) Quality assessment #v(0.3em) Contrast]
  ]
)

===

#heading[Derivatives = Edge Detection]

#text(size: 20pt)[Gradient measures change rate:] #v(0.5em)
#align(center)[#text(size: 24pt)[[gradient: (df/dx, df/dy)]]]
#v(1em)
#grid(columns: (1fr, 1fr), gutter: 2em,
  [#text(size: 18pt)[Sobel: Horizontal/vertical edges]],
  [#text(size: 18pt)[Canny: Gaussian + gradient + threshold]]
)

===

#heading[Integration in Image Analysis]

#text(size: 20pt)[Accumulates values over region:] #v(0.5em)
#align(center)[#text(size: 28pt)[integral f(x) dx]]
#v(1em)
#grid(columns: (1fr, 1fr), gutter: 2em,
  [#text(size: 18pt)[Applications: Moments, Area, Centroid]],
  [#text(size: 18pt)[Simpson Rule: Accurate numerical]]
)

===

#heading[Interpolation = Image Resizing]

#text(size: 20pt)[How to resize an image?] #v(0.5em)
#grid(columns: (1fr, 1fr), gutter: 2em,
  [
    #text(size: 18pt)[
      Nearest Neighbor: Blocky
      Bilinear: 4 neighbors
      Bicubic: 16 neighbors, smooth
    ]
  ],
  [
    #text(size: 20pt, weight: "bold", fill: accent)[
      Fit polynomial through known points to estimate new values
    ]
  ]
)

===

#heading[Linear Systems in Image Restoration]

#text(size: 20pt)[Degradation model:] #v(0.5em)
#align(center)[#text(size: 24pt)[$g = H f + n$]]
#text(size: 16pt)[g=observed, H=degrade, f=original, n=noise]
#v(1em)
#text(size: 18pt)[Jacobi Method: Solve A x = b iteratively]
#v(0.5em)
#text(size: 18pt)[Uses: Deblurring, denoising, inpainting]

===

#heading[Series Approximation in Images]

#text(size: 20pt)[Signal = sum of basis functions:] #v(0.5em)
#align(center)[#text(size: 24pt)[f(x) = sum a_k g_k(x)]]
#v(1em)
#grid(columns: (1fr, 1fr), gutter: 2em,
  [#text(size: 18pt)[Fourier: Sin/cos → Frequency domain]],
  [#text(size: 18pt)[Wavelets: Localized → Multi-resolution]]
)
#text(size: 16pt)[Uses: Compression, denoising, features]

===

#heading[2D Function Visualization]

#text(size: 20pt)[Understand intensity profiles:] #v(0.5em)
#grid(columns: (1fr, 1fr), gutter: 2em,
  [
    #text(size: 18pt)[Gaussian: blur kernel #v(0.3em) Sigmoid: activation #v(0.3em) Sinc: diffraction]
  ],
  [
    #text(size: 18pt)[Log: dynamic range #v(0.3em) Exponential: histogram equalization]
  ]
)
#v(1em)
#text(size: 20pt, fill: accent)[Curve understanding → better algorithms]

===

#heading[3D Surface Representation]

#text(size: 20pt)[Depth maps and surfaces:] #v(0.5em)
#text(size: 18pt)[(x, y, z) where z = intensity]
#v(0.5em)
#text(size: 18pt)[Types: Mesh, Surface, Contour]
#v(0.5em)
#text(size: 18pt)[Uses: Terrain, object shape, medical]

===

#heading[Python vs MATLAB]

#grid(columns: (1fr, 1fr), gutter: 1.5em,
  [
    #text(size: 20pt, weight: "bold")[MATLAB]
    #text(size: 16pt)[Academic standard #v(0.3em) Good for prototyping #v(0.3em) Con: Expensive license #v(0.3em) Con: Closed ecosystem]
  ],
  [
    #text(size: 20pt, weight: "bold", fill: rgb("#16A34A"))[Python]
    #text(size: 16pt)[Free & open source #v(0.3em) OpenCV, scikit-image #v(0.3em) TensorFlow, PyTorch #v(0.3em) Industry standard]
  ]
)
#v(1em)
#align(center)[#text(size: 22pt, weight: "bold", fill: accent)[Python is the CV/ML standard]]

===

#heading[What We Built]

#grid(columns: (1fr, 1fr, 1fr, 1fr), gutter: 0.5em,
  [#align(center)[#text(size: 24pt)[Python] #text(size: 16pt)[Language]]],
  [#align(center)[#text(size: 24pt)[NumPy] #text(size: 16pt)[Matrices]]],
  [#align(center)[#text(size: 24pt)[Matplotlib] #text(size: 16pt)[Plots]]],
  [#align(center)[#text(size: 24pt)[Streamlit] #text(size: 16pt)[Web UI]]]
)
#v(1.5em)
#text(size: 20pt)[Interactive web app with 14 modules]

===

#heading[Mathematics -> Image Processing]

#v(1em)
#text(size: 20pt)[Matrix --> Filtering & Transforms]
#v(0.5em)
#text(size: 20pt)[Derivatives --> Edge Detection]
#v(0.5em)
#text(size: 20pt)[Integration --> Region Analysis]
#v(0.5em)
#text(size: 20pt)[Interpolation --> Resizing]
#v(0.5em)
#text(size: 20pt)[Linear Systems --> Restoration]

===

#heading[Next Steps]

#grid(columns: (1fr, 1fr), gutter: 2em,
  [
    #text(size: 20pt, weight: "bold")[Practical Skills]
    #text(size: 18pt)[OpenCV #v(0.3em) Convolution #v(0.3em) FFT #v(0.3em) Histograms]
  ],
  [
    #text(size: 20pt, weight: "bold")[Deep Learning]
    #text(size: 18pt)[CNN #v(0.3em) Classification #v(0.3em) Detection #v(0.3em) Segmentation]
  ]
)
#v(1em)
#text(size: 22pt, weight: "bold", fill: accent)[These foundations enable advanced CV]

===

#align(center + horizon)[
  #text(size: 48pt, weight: "bold", accent)[Thank You]
  #v(1em)
  #text(size: 24pt)[Questions?]
]