from tkinter import *

def calc_bmi(h, w):
    """計算 BMI 並回傳數值與分類"""
    bmi = w / (h/100)**2
    bmi = round(bmi, 1)
    if bmi >= 35:
        status = "重度肥胖"
    elif bmi >= 30:
        status = "中度肥胖"
    elif bmi >= 27:
        status = "輕度肥胖"
    elif bmi >= 24:
        status = "體重過重"
    elif bmi >= 18.5:
        status = "正常體位"
    else:
        status = "體重過輕"
    return bmi, status

def cal_bmi():
    try:
        h = float(h_input.get())
        w = float(w_input.get())
        bmi, status = calc_bmi(h, w)
        bmi_label["text"] = f"您的 BMI: {bmi} ({status})"
    except ValueError:
        bmi_label["text"] = "請輸入正確數字！"

def clear_inputs():
    """清除輸入框與結果"""
    h_input.delete(0, END)
    w_input.delete(0, END)
    bmi_label["text"] = "您的 BMI: 0"

# GUI 視窗
window = Tk()
window.title("BMI 計算機")
window.geometry("280x200")
window.config(padx=70, pady=55)  # 你調整的置中設定

h_label = Label(text="身高 (cm)")
h_label.grid(row=0, column=0)
h_input = Entry(width=10)
h_input.grid(row=0, column=1)

w_label = Label(text="體重 (kg)")
w_label.grid(row=1, column=0)
w_input = Entry(width=10)
w_input.grid(row=1, column=1)

bmi_label = Label(text="您的 BMI: 0")
bmi_label.grid(row=2, column=0, columnspan=2)

button_calc = Button(text="計算", command=cal_bmi)
button_calc.grid(row=3, column=0)

button_clear = Button(text="清除", command=clear_inputs)
button_clear.grid(row=3, column=1)

window.mainloop()
