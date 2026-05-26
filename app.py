from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

# ─── ARITMATIKA ───────────────────────────────────────────────────────────────

def hitung_aritmatika(op, a, b=None):
    a = float(a)
    steps = []
    result = None
    formula = ""

    if op == "tambah":
        result = a + float(b)
        formula = f"{a} + {float(b)} = {result}"
        steps = [f"Menjumlahkan {a} dengan {float(b)}", f"Hasil: {result}"]
    elif op == "kurang":
        result = a - float(b)
        formula = f"{a} - {float(b)} = {result}"
        steps = [f"Mengurangkan {float(b)} dari {a}", f"Hasil: {result}"]
    elif op == "kali":
        result = a * float(b)
        formula = f"{a} × {float(b)} = {result}"
        steps = [f"Mengalikan {a} dengan {float(b)}", f"Hasil: {result}"]
    elif op == "bagi":
        if float(b) == 0:
            raise ValueError("Pembagian dengan nol tidak diizinkan")
        result = a / float(b)
        formula = f"{a} ÷ {float(b)} = {result}"
        steps = [f"Membagi {a} dengan {float(b)}", f"Hasil: {result}"]
    elif op == "pangkat":
        result = a ** float(b)
        formula = f"{a}^{float(b)} = {result}"
        steps = [f"Memangkatkan {a} dengan eksponen {float(b)}", f"Hasil: {result}"]
    elif op == "akar":
        if a < 0:
            raise ValueError("Akar dari bilangan negatif tidak real")
        result = math.sqrt(a)
        formula = f"√{a} = {result}"
        steps = [f"Menghitung akar kuadrat dari {a}", f"√{a} = {result}"]
    elif op == "modulus":
        if float(b) == 0:
            raise ValueError("Pembagian dengan nol tidak diizinkan")
        result = a % float(b)
        formula = f"{a} mod {float(b)} = {result}"
        steps = [
            f"Membagi {a} dengan {float(b)}",
            f"Hasil bagi: {int(a // float(b))}",
            f"Sisa: {a} - ({int(a // float(b))} × {float(b)}) = {result}"
        ]
    elif op == "floor":
        if float(b) == 0:
            raise ValueError("Pembagian dengan nol tidak diizinkan")
        result = a // float(b)
        formula = f"{a} // {float(b)} = {result}"
        steps = [
            f"Melakukan floor division {a} dengan {float(b)}",
            f"Hasil dibagi: {a / float(b):.4f}",
            f"Dibulatkan ke bawah: {result}"
        ]
    else:
        raise ValueError(f"Operasi aritmatika tidak dikenal: {op}")

    return {"result": result, "formula": formula, "steps": steps}


# ─── LOGIKA ──────────────────────────────────────────────────────────────────

def hitung_logika(op, a, b=None):
    a = bool(int(a))
    steps = []
    result = None
    formula = ""
    a_str = "TRUE" if a else "FALSE"

    if b is not None:
        b = bool(int(b))
        b_str = "TRUE" if b else "FALSE"

    if op == "and":
        result = a and b
        formula = f"{a_str} AND {b_str} = {'TRUE' if result else 'FALSE'}"
        steps = [
            f"Nilai A = {a_str}, Nilai B = {b_str}",
            "AND bernilai TRUE hanya jika KEDUA operand TRUE",
            f"Hasil: {formula}"
        ]
    elif op == "or":
        result = a or b
        formula = f"{a_str} OR {b_str} = {'TRUE' if result else 'FALSE'}"
        steps = [
            f"Nilai A = {a_str}, Nilai B = {b_str}",
            "OR bernilai TRUE jika SALAH SATU operand TRUE",
            f"Hasil: {formula}"
        ]
    elif op == "not":
        result = not a
        formula = f"NOT {a_str} = {'TRUE' if result else 'FALSE'}"
        steps = [
            f"Nilai A = {a_str}",
            "NOT membalik nilai boolean",
            f"Hasil: {formula}"
        ]
    elif op == "xor":
        result = a ^ b
        formula = f"{a_str} XOR {b_str} = {'TRUE' if result else 'FALSE'}"
        steps = [
            f"Nilai A = {a_str}, Nilai B = {b_str}",
            "XOR bernilai TRUE jika nilai A dan B BERBEDA",
            f"A ≠ B? {'Ya' if a != b else 'Tidak'} → Hasil: {'TRUE' if result else 'FALSE'}"
        ]
    elif op == "nand":
        result = not (a and b)
        formula = f"{a_str} NAND {b_str} = {'TRUE' if result else 'FALSE'}"
        steps = [
            f"Nilai A = {a_str}, Nilai B = {b_str}",
            f"Langkah 1 - AND: {a_str} AND {b_str} = {'TRUE' if (a and b) else 'FALSE'}",
            f"Langkah 2 - NOT hasil AND: {'TRUE' if result else 'FALSE'}"
        ]
    elif op == "nor":
        result = not (a or b)
        formula = f"{a_str} NOR {b_str} = {'TRUE' if result else 'FALSE'}"
        steps = [
            f"Nilai A = {a_str}, Nilai B = {b_str}",
            f"Langkah 1 - OR: {a_str} OR {b_str} = {'TRUE' if (a or b) else 'FALSE'}",
            f"Langkah 2 - NOT hasil OR: {'TRUE' if result else 'FALSE'}"
        ]

    return {
        "result": "TRUE" if result else "FALSE",
        "formula": formula,
        "steps": steps
    }


# ─── TRANSFORMASI ─────────────────────────────────────────────────────────────

def konversi_basis(nilai, dari, ke):
    nilai = str(nilai).strip()
    basis_map = {"decimal": 10, "binary": 2, "octal": 8, "hex": 16}
    basis_dari = basis_map[dari]
    basis_ke = basis_map[ke]

    # Parse to decimal first
    decimal = int(nilai, basis_dari)
    steps = [f"Input: {nilai} (basis {basis_dari})"]
    steps.append(f"Konversi ke desimal: {decimal}")

    # Convert to target
    if basis_ke == 10:
        result = str(decimal)
    elif basis_ke == 2:
        result = bin(decimal)[2:]
    elif basis_ke == 8:
        result = oct(decimal)[2:]
    elif basis_ke == 16:
        result = hex(decimal)[2:].upper()

    steps.append(f"Konversi {decimal} (desimal) ke basis {basis_ke}: {result}")
    formula = f"{nilai}₍{basis_dari}₎ = {result}₍{basis_ke}₎"
    return {"result": result, "formula": formula, "steps": steps}


def konversi_suhu(nilai, dari, ke):
    nilai = float(nilai)
    steps = [f"Nilai awal: {nilai}° {dari.capitalize()}"]

    # To Celsius first
    if dari == "celsius":
        c = nilai
    elif dari == "fahrenheit":
        c = (nilai - 32) * 5/9
        steps.append(f"→ Celsius: ({nilai} - 32) × 5/9 = {c:.4f}°C")
    elif dari == "kelvin":
        c = nilai - 273.15
        steps.append(f"→ Celsius: {nilai} - 273.15 = {c:.4f}°C")
    elif dari == "reamur":
        c = nilai * 5/4
        steps.append(f"→ Celsius: {nilai} × 5/4 = {c:.4f}°C")

    # Celsius to target
    if ke == "celsius":
        result = c
    elif ke == "fahrenheit":
        result = c * 9/5 + 32
        steps.append(f"→ Fahrenheit: {c:.4f} × 9/5 + 32 = {result:.4f}°F")
    elif ke == "kelvin":
        result = c + 273.15
        steps.append(f"→ Kelvin: {c:.4f} + 273.15 = {result:.4f} K")
    elif ke == "reamur":
        result = c * 4/5
        steps.append(f"→ Réaumur: {c:.4f} × 4/5 = {result:.4f}°Ré")

    simbol = {"celsius": "°C", "fahrenheit": "°F", "kelvin": "K", "reamur": "°Ré"}
    formula = f"{nilai}{simbol[dari]} = {result:.4f}{simbol[ke]}"
    return {"result": round(result, 4), "formula": formula, "steps": steps}


def konversi_mata_uang(nilai, dari, ke):
    nilai = float(nilai)
    # Static rates relative to IDR
    rates_to_idr = {
        "IDR": 1,
        "USD": 16350,
        "EUR": 17800,
        "SGD": 12100,
        "MYR": 3700,
        "JPY": 109,
        "GBP": 20900,
        "AUD": 10600,
    }
    nilai_idr = nilai * rates_to_idr[dari]
    result = nilai_idr / rates_to_idr[ke]
    steps = [
        f"Nilai awal: {nilai} {dari}",
        f"Konversi ke IDR: {nilai} × {rates_to_idr[dari]:,} = {nilai_idr:,.2f} IDR",
        f"Konversi IDR ke {ke}: {nilai_idr:,.2f} ÷ {rates_to_idr[ke]:,} = {result:,.4f} {ke}",
        "⚠️ Menggunakan kurs statis (tidak real-time)"
    ]
    formula = f"{nilai} {dari} = {result:,.4f} {ke}"
    return {"result": round(result, 4), "formula": formula, "steps": steps}


def hitung_faktorial(n):
    n = int(n)
    if n < 0:
        raise ValueError("Faktorial tidak terdefinisi untuk bilangan negatif")
    if n > 20:
        raise ValueError("Input terlalu besar (maksimal 20)")
    steps = [f"Menghitung {n}!"]
    hasil = 1
    ekspresi = []
    for i in range(1, n+1):
        hasil *= i
        ekspresi.append(str(i))
    langkah = " × ".join(ekspresi) if ekspresi else "1"
    steps.append(f"{n}! = {langkah} = {hasil}")
    formula = f"{n}! = {hasil}"
    return {"result": hasil, "formula": formula, "steps": steps}


def hitung_fibonacci(n):
    n = int(n)
    if n < 1 or n > 30:
        raise ValueError("Input harus antara 1 dan 30")
    fib = [0, 1]
    for i in range(2, n+1):
        fib.append(fib[-1] + fib[-2])
    deret = fib[:n+1]
    steps = [
        f"Deret Fibonacci hingga F({n})",
        "F(0)=0, F(1)=1",
        f"Setiap suku = dua suku sebelumnya dijumlahkan",
        f"Deret: {', '.join(map(str, deret))}"
    ]
    formula = f"F({n}) = {deret[n]}"
    return {"result": deret[n], "formula": formula, "steps": steps, "deret": deret}


# ─── ROUTES ──────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/aritmatika", methods=["POST"])
def api_aritmatika():
    try:
        data = request.get_json()
        hasil = hitung_aritmatika(data["op"], data["a"], data.get("b"))
        return jsonify({"success": True, **hasil})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route("/api/logika", methods=["POST"])
def api_logika():
    try:
        data = request.get_json()
        hasil = hitung_logika(data["op"], data["a"], data.get("b"))
        return jsonify({"success": True, **hasil})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route("/api/basis", methods=["POST"])
def api_basis():
    try:
        data = request.get_json()
        hasil = konversi_basis(data["nilai"], data["dari"], data["ke"])
        return jsonify({"success": True, **hasil})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route("/api/suhu", methods=["POST"])
def api_suhu():
    try:
        data = request.get_json()
        hasil = konversi_suhu(data["nilai"], data["dari"], data["ke"])
        return jsonify({"success": True, **hasil})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route("/api/matauang", methods=["POST"])
def api_matauang():
    try:
        data = request.get_json()
        hasil = konversi_mata_uang(data["nilai"], data["dari"], data["ke"])
        return jsonify({"success": True, **hasil})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route("/api/faktorial", methods=["POST"])
def api_faktorial():
    try:
        data = request.get_json()
        hasil = hitung_faktorial(data["n"])
        return jsonify({"success": True, **hasil})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route("/api/fibonacci", methods=["POST"])
def api_fibonacci():
    try:
        data = request.get_json()
        hasil = hitung_fibonacci(data["n"])
        return jsonify({"success": True, **hasil})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


if __name__ == "__main__":
    app.run(debug=True)
