import pickle

def load_model_and_encoder():
    with open("model_predict_gaya_bljr_lr.pkl", "rb") as f:
        model = pickle.load(f)

    with open("label_encoder_predict_gaya_bljr_lr.pkl", "rb") as f:
        encoder = pickle.load(f)

    return model, encoder