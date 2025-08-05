import numpy as np

# Fungsi prediksi gaya belajar
def prediksi_label(model, encoder, visual, auditory, kinesthetic):
    input_data = np.array([[visual, auditory, kinesthetic]])
    pred = model.predict(input_data)
    label = encoder.inverse_transform(pred)[0]

    return label

# Fungsi proses jawaban
def proses_jawaban(jawaban_list):
    visual = auditory = kinesthetic = 0.0
    for j in jawaban_list:
        jenis = list(j.upper())
        bobot = 7.5 / len(jenis) if jenis else 0

        if 'V' in jenis:
            visual += bobot
        if 'A' in jenis:
            auditory += bobot
        if 'K' in jenis:
            kinesthetic += bobot

    # Sudah dalam skala 25, tidak perlu scaling ulang
    visual_scaled = round(visual, 2)
    auditory_scaled = round(auditory, 2)
    kinesthetic_scaled = round(kinesthetic, 2)

    return visual_scaled, auditory_scaled, kinesthetic_scaled