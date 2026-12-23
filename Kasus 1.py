
# ==========================================
# KASUS 1: SKRINING TBC
# ==========================================

def hitung_tbc(prevalensi, total=2000):

    sensitivitas = 0.90
    false_positive_rate = 0.10

    # Menghitung jumlah pasien
    sakit = total * prevalensi
    sehat = total - sakit

    # Menghitung Confusion Matrix
    TP = sakit * sensitivitas
    FN = sakit - TP
    FP = sehat * false_positive_rate
    TN = sehat - FP

    # Menghitung probabilitas Bayes
    probabilitas_positif = TP / (TP + FP)

    # Menghitung metrik evaluasi
    accuracy = (TP + TN) / total
    precision = TP / (TP + FP)
    recall = TP / (TP + FN)
    specificity = TN / (TN + FP)
    npv = TN / (TN + FN)
    f1_score = 2 * precision * recall / (precision + recall)

    # Menampilkan hasil
    print("\n================================")
    print("HASIL SKRINING TBC")
    print("================================")

    print("Prevalensi:", prevalensi * 100, "%")
    print("Jumlah pasien:", total)
    print("Pasien sakit:", sakit)
    print("Pasien sehat:", sehat)

    print("\nCONFUSION MATRIX")
    print("True Positive (TP):", TP)
    print("False Negative (FN):", FN)
    print("False Positive (FP):", FP)
    print("True Negative (TN):", TN)

    print("\nHASIL PERHITUNGAN")
    print(f"P(Sakit | Positif): {probabilitas_positif*100:.2f}%")
    print(f"Accuracy: {accuracy*100:.2f}%")
    print(f"Precision: {precision*100:.2f}%")
    print(f"Recall: {recall*100:.2f}%")
    print(f"Specificity: {specificity*100:.2f}%")
    print(f"NPV: {npv*100:.2f}%")
    print(f"F1-Score: {f1_score*100:.2f}%")


# Perhitungan prevalensi 5%
hitung_tbc(0.05)

# Perhitungan prevalensi 25%
hitung_tbc(0.25)
