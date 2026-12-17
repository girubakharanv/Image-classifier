# Fashion-MNIST Studio
Open preview/selvedge.html for an offline home-page preview. The live app provides the interactive sections and predictions.

## Run locally
Extract the whole ZIP. Open a terminal inside FashionStudio. Use Python 3.11 or 3.12.
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local address printed in the terminal. Each page can be bookmarked, for example /?page=prediction.

## Try the classifier
Choose Prediction, then Notebook sample. The included ankle boot is the exact first training image printed in your notebook. For a new image, crop around one centered garment against a plain background, upload it, and inspect the processed input. The automatic setting estimates background polarity from the border. Use Light or Dark to override it. The app uses the supplied H5 directly with training disabled. It displays the three highest softmax scores.

## Contact
Contact displays the developer profile and direct links to GitHub, LinkedIn, and Email. Uploaded prediction images are processed in memory.

## Assets
Editorial backgrounds are generated illustrations in a photographic style. The bundled display fonts have their corresponding licenses in assets/. All imagery and fonts work offline once Python dependencies are installed.
