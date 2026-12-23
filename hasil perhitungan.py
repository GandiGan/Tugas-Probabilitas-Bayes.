
# ==========================================
# KASUS 1 DAN KASUS 2
# VERIFIKASI HASIL DAN KESIMPULAN OTOMATIS
# ==========================================

# ------------------------------------------
# VERIFIKASI KASUS 1: SKRINING TBC
# ------------------------------------------

def verifikasi_tbc(prevalensi, total=2000):

    sensitivitas = 0.90
    fpr = 0.10

    sakit = total * prevalensi
    sehat = total - sakit

    TP = sakit * sensitivitas
    FN = sakit - TP
    FP = sehat * fpr
    TN = sehat - FP

    accuracy = (TP + TN) / total
    precision = TP / (TP + FP)
    recall = TP / (TP + FN)
    specificity = TN / (TN + FP)
    npv = TN / (TN + FN)
    f1 = 2 * precision * recall / (precision + recall)

    probabilitas = TP / (TP + FP)

    print("\n===== HASIL KASUS 1 =====")
    print("Prevalensi:", prevalensi * 100, "%")
    print(f"P(Sakit | Positif): {probabilitas*100:.2f}%")
    print(f"Accuracy: {accuracy*100:.2f}%")
    print(f"Precision: {precision*100:.2f}%")
    print(f"Recall: {recall*100:.2f}%")
    print(f"Specificity: {specificity*100:.2f}%")
    print(f"NPV: {npv*100:.2f}%")
    print(f"F1-Score: {f1*100:.2f}%")


# ------------------------------------------
# VERIFIKASI KASUS 2: NAIVE BAYES
# ------------------------------------------

prior = {
    "Tifus": 60 / 200,
    "Virus": 140 / 200
}

likelihood = {
    "Tifus": {
        "demam_ya": 0.80,
        "lidah_ya": 0.70,
        "lidah_tidak": 0.30,
        "mual_ya": 0.60,
        "mual_tidak": 0.40
    },

    "Virus": {
        "demam_ya": 0.20,
        "lidah_ya": 0.10,
        "lidah_tidak": 0.90,
        "mual_ya": 0.50,
        "mual_tidak": 0.50
    }
}


def verifikasi_pasien(nama, gejala):

    skor_tifus = prior["Tifus"]
    skor_virus = prior["Virus"]

    for item in gejala:
        skor_tifus *= likelihood["Tifus"][item]
        skor_virus *= likelihood["Virus"][item]

    evidence = skor_tifus + skor_virus

    posterior_tifus = skor_tifus / evidence
    posterior_virus = skor_virus / evidence

    # Kesimpulan diagnosis otomatis
    if posterior_tifus > posterior_virus:
        diagnosis = "Tifus"
    else:
        diagnosis = "Infeksi Virus"

    print("\n===== HASIL", nama, "=====")
    print(f"Posterior Tifus: {posterior_tifus*100:.2f}%")
    print(f"Posterior Virus: {posterior_virus*100:.2f}%")
    print("Kesimpulan diagnosis:", diagnosis)


# Menjalankan semua pengujian

verifikasi_tbc(0.05)
verifikasi_tbc(0.25)

verifikasi_pasien(
    "PASIEN A",
    ["demam_ya", "lidah_tidak", "mual_ya"]
)

verifikasi_pasien(
    "PASIEN B",
    ["demam_ya", "lidah_ya", "mual_tidak"]
)

print("\n================================")
print("SEMUA PERHITUNGAN SELESAI")
print("================================")
