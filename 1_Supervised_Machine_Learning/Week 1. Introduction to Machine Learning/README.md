# Week 1: Introduction to Machine Learning (Machine Learning မိတ်ဆက်)

ဒီ Folder ထဲမှာ **Supervised Machine Learning** သင်တန်းရဲ့ ပထမအပတ် (Week 1) အတွင်း လေ့လာခဲ့တဲ့ သင်ခန်းစာ အနှစ်ချုပ်များ၊ လက်တွေ့ Jupyter Notebooks များနဲ့ ကိုယ်တိုင်ရေးမှတ်ထားတဲ့ လက်ရေး Note များကို စုစည်းထားပါတယ်။

---

##  အဓိက လေ့လာခဲ့သော အကြောင်းအရာများ (Key Concepts)

### ၁။ Supervised vs. Unsupervised Learning
* **Supervised Learning (အဖြေမှန် ပါဝင်သော သင်ယူမှု):** Input ($x$) နဲ့ မှန်ကန်တဲ့ Output အဖြေ ($y$) နှစ်ခုလုံး ပေးထားပြီး Model ကို လေ့ကျင့်ပေးခြင်း ဖြစ်ပါတယ်။
  * **Regression:** ဆက်တိုက်ကိန်းဂဏန်း တန်ဖိုးတစ်ခုခုကို ခန့်မှန်းခြင်း (ဥပမာ - အိမ်အကျယ်အဝန်းကို ကြည့်ပြီး အိမ်ဈေးနှုန်း ခန့်မှန်းခြင်း)။
  * **Classification:** အမျိုးအစား ခွဲခြားခြင်း (ဥပမာ - အကျိတ်တစ်ခုက ကင်ဆာ ဟုတ်/မဟုတ် ခွဲခြားခြင်း)။
* **Unsupervised Learning (အဖြေမှန် မပါဝင်သော သင်ယူမှု):** Output အဖြေ ($y$) ကြိုမပေးထားဘဲ Data တွေကြားက တူညီမှု ပုံစံ (Pattern) တွေကို အလိုအလျောက် ရှာဖွေစုစည်းခြင်း (ဥပမာ - Clustering) ဖြစ်ပါတယ်။

---

### ၂။ Linear Regression Model (မျဉ်းဖြောင့် ပုံစံခွက်)
Input feature တစ်ခုတည်း ($x$) ကို သုံးပြီး Output ($\hat{y}$) ကို ခန့်မှန်းပေးမယ့် ညီမျှခြင်း ဖြစ်ပါတယ်-

$$f_{w,b}(x^{(i)}) = wx^{(i)} + b$$

* $w$ (**Weight**): မျဉ်းဖြောင့်ရဲ့ အတက်အဆင်း စောင်းနှုန်း (Slope) ကို ထိန်းချုပ်ပါတယ်။
* $b$ (**Bias**): မျဉ်းဖြောင့် Y-ဝင်ရိုးကို ဖြတ်မယ့် အမှတ် (Y-intercept) ကို ထိန်းချုပ်ပါတယ်။

---

### ၃။ Squared Error Cost Function
Model ရဲ့ ခန့်မှန်းချက် $f_{w,b}(x^{(i)})$ နဲ့ တကယ့်အဖြေ $y^{(i)}$ တို့ကြား ဘယ်လောက်ထိ လွဲချော်နေသလဲဆိုတာကို တိုင်းတာပေးတဲ့ ညီမျှခြင်း ဖြစ်ပါတယ်-

$$J(w,b) = \frac{1}{2m} \sum_{i = 0}^{m-1} (f_{w,b}(x^{(i)}) - y^{(i)})^2$$

* **ရည်မှန်းချက်:** Cost တန်ဖိုး $J(w,b)$ အနည်းဆုံး (Minimum) ဖြစ်စေမယ့် $w$ နဲ့ $b$ တန်ဖိုးတွေကို ရှာဖွေဖို့ ဖြစ်ပါတယ်။
* Cost မျက်နှာပြင် (3D Surface) ဟာ ပန်းကန်လုံးပုံစံ (Convex bowl shape) ဖြစ်နေတာကြောင့် အနိမ့်ဆုံးအမှတ် (Global Minimum) တစ်ခုတည်းသာ ရှိပါတယ်။

---

### ၄။ Gradient Descent Algorithm
Cost $J(w,b)$ အနည်းဆုံးဖြစ်စေမယ့် $w$ နဲ့ $b$ တန်ဖိုးတွေကို အလိုအလျောက် ရှာဖွေပေးတဲ့ နည်းလမ်းဖြစ်ပါတယ်။ လက်ရှိရောက်နေတဲ့ နေရာရဲ့ စောင်းနှုန်း (Derivative / Gradient) ကို တွက်ချက်ပြီး တောင်အောက်ဆီ တစ်လှမ်းချင်း ဆင်းသွားပါတယ်-

$$w = w - \alpha \frac{\partial J(w,b)}{\partial w}$$

$$b = b - \alpha \frac{\partial J(w,b)}{\partial b}$$

* **Learning Rate ($\alpha$):** ခြေလှမ်းအရွယ်အစားကို ထိန်းချုပ်ပါတယ်။ $\alpha$ အရမ်းသေးရင် အဖြေရဖို့ ကြာမြင့်နိုင်ပြီး၊ အရမ်းကြီးလွန်းရင်တော့ အနိမ့်ဆုံးအမှတ်ကို ကျော်လွန်ပြီး အပြင်ဘက် လွင့်ထွက် (Diverge) သွားနိုင်ပါတယ်။
* **Simultaneous Update:** $w$ နဲ့ $b$ နှစ်ခုလုံးကို တစ်ပြိုင်နက်တည်း Update လုပ်ပေးရပါတယ်။

---

##  လက်တွေ့ လေ့ကျင့်ခဲ့သော Labs များ (Jupyter Notebooks)

| Lab ဖိုင်အမည် | အဓိက လေ့လာခဲ့သည့် အပိုင်း |
| :--- | :--- |
| [`C1_W1_Lab01_Python_Jupyter_Soln.ipynb`](./C1_W1_Lab01_Python_Jupyter_Soln.ipynb) | Jupyter Notebook အသုံးပြုပုံနှင့် Python `f-string` အခြေခံ |
| [`C1_W1_Lab03_Model_Representation_Soln.ipynb`](./C1_W1_Lab03_Model_Representation_Soln.ipynb) | NumPy array များဖြင့် Linear Regression Model တည်ဆောက်ခြင်းနှင့် Graph ဆွဲခြင်း |
| [`C1_W1_Lab04_Cost_function_Soln.ipynb`](./C1_W1_Lab04_Cost_function_Soln.ipynb) | Cost Function ကုဒ်ရေးသားခြင်းနှင့် 3D Surface / Contour Plot များ လေ့လာခြင်း |
| [`C1_W1_Lab05_Gradient_Descent_Soln.ipynb`](./C1_W1_Lab05_Gradient_Descent_Soln.ipynb) | Gradient Descent ကို အစအဆုံး ရေးသားခြင်းနှင့် Learning Rate ($\alpha$) စမ်းသပ်ခြင်း |

---

##  လက်ရေးမှတ်စုများ (Handwritten Notes)

*  **[Week 1 Handwritten Notes (PDF)](./handwritten_notes/Week1_Notes.pdf)** *(သင်၏ PDF ဖိုင်အမည်နှင့် လမ်းကြောင်းအတိုင်း ပြန်ညှိပေးပါ)*

---

##  ကိုယ်ပိုင် သုံးသပ်ချက် (Key Takeaway)
သင်္ချာညီမျှခြင်းတွေကို ကုဒ်အဖြစ် ပြောင်းရေးတဲ့အခါ `for` loop တွေ၊ Array ကြိုတင်သတ်မှတ်တာတွေ (`np.zeros`) ကြောင့် အစပိုင်းမှာ ရှုပ်ထွေးသလို ထင်ရပေမဲ့ အဓိက အနှစ်သာရကတော့ ညီမျှခြင်းတစ်ကြောင်းချင်းစီကို ကွန်ပျူတာ နားလည်အောင် အဆင့်ဆင့် ခွဲရေးပေးလိုက်ခြင်းပဲ ဖြစ်ပါတယ်။