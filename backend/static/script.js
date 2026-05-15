function predict() {

    let data = {
        age: +age.value,
        trestbps: +trestbps.value,
        chol: +chol.value,
        thalch: +thalch.value,
        oldpeak: +oldpeak.value,

        sex_Male: sex.value === "Male" ? 1 : 0,

        cp_atypical_angina: cp.value === "Atypical" ? 1 : 0,
        cp_non_anginal: cp.value === "Non-anginal" ? 1 : 0,
        cp_typical_angina: cp.value === "Typical" ? 1 : 0,

        fbs_True: fbs.value === "Yes" ? 1 : 0,

        restecg_normal: restecg.value === "Normal" ? 1 : 0,
        restecg_st_t_wave_abnormality: restecg.value === "Abnormal" ? 1 : 0,

        exang_True: exang.value === "Yes" ? 1 : 0,

        slope_flat: slope.value === "Flat" ? 1 : 0,
        slope_upsloping: slope.value === "Upsloping" ? 1 : 0,

        ca_1_0: ca.value === "1" ? 1 : 0,
        ca_2_0: ca.value === "2" ? 1 : 0,
        ca_3_0: ca.value === "3" ? 1 : 0,

        thal_normal: thal.value === "Normal" ? 1 : 0,
        thal_reversable_defect: thal.value === "Reversible" ? 1 : 0
    };

    fetch("/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(res => {
        document.getElementById("result").innerText =
            res.prediction === 1
            ? "⚠️ Disease Detected"
            : "✅ No Disease";
    });
}