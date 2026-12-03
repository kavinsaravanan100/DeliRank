



import tkinter as tk
from tkinter import messagebox
import os
import random
from PIL import Image, ImageTk

selected_comparison_data = None
selected_dish = None
selected_username = None
selected_restaurant_name = ""

USER_FILE = "users.txt"


# =========================================================
#                    USER FUNCTIONS
# =========================================================

def load_users():
    users = {}

    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            for line in f:
                if ',' in line:
                    u, p = line.strip().split(',', 1)
                    users[u] = p

    return users


def save_user(username, password):
    with open(USER_FILE, "a") as f:
        f.write(f"{username},{password}\n")


def login():
    username = username_entry.get()
    password = password_entry.get()
    users = load_users()

    if username in users and users[username] == password:
        messagebox.showinfo("Login Success", f"Welcome, {username}!")
        root.destroy()
        open_home(username)
    else:
        messagebox.showerror(
            "Login Failed", "Invalid username or password."
        )


def register():
    username = reg_username_entry.get().strip()
    password = reg_password_entry.get()

    if not username or not password:
        messagebox.showerror(
            "Error", "Please enter a username and password."
        )
        return

    users = load_users()

    if username in users:
        messagebox.showerror("Error", "Username already exists.")
    else:
        save_user(username, password)
        messagebox.showinfo("Success", "Registration successful!")
        register_window.destroy()


# =========================================================
#                    REGISTER PAGE
# =========================================================

def show_register():
    global register_window
    global reg_username_entry
    global reg_password_entry

    register_window = tk.Toplevel(root)
    register_window.title("Register")
    register_window.geometry("400x400")
    register_window.configure(bg="#6A0DAD")

    tk.Label(
        register_window,
        text="🛒",
        font=("Arial", 38, "bold"),
        fg="white",
        bg="#6A0DAD"
    ).pack(pady=(25, 5))

    tk.Label(
        register_window,
        text="Welcome aboard!",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#6A0DAD"
    ).pack()

    tk.Label(
        register_window,
        text="Let's satisfy those cravings",
        font=("Arial", 12, "italic"),
        fg="#E8D5FF",
        bg="#6A0DAD"
    ).pack(pady=(2, 20))

    frame = tk.Frame(
        register_window,
        bg="white",
        padx=25,
        pady=20,
        highlightbackground="#FF6F61",
        highlightthickness=2
    )
    frame.pack(pady=5)

    tk.Label(
        frame,
        text="Create Account",
        font=("Arial", 16, "bold"),
        bg="white",
        fg="#333333"
    ).pack(pady=(0, 12))

    tk.Label(
        frame,
        text="Username",
        font=("Arial", 10, "bold"),
        bg="white",
        fg="#333333"
    ).pack(anchor="w")

    reg_username_entry = tk.Entry(
        frame, width=30, relief="groove", bd=2
    )
    reg_username_entry.pack(pady=5)

    tk.Label(
        frame,
        text="Password",
        font=("Arial", 10, "bold"),
        bg="white",
        fg="#333333"
    ).pack(anchor="w")

    reg_password_entry = tk.Entry(
        frame,
        show="*",
        width=30,
        relief="groove",
        bd=2
    )
    reg_password_entry.pack(pady=5)

    tk.Button(
        frame,
        text="Register",
        width=18,
        bg="#FF6F61",
        fg="white",
        font=("Arial", 10, "bold"),
        activebackground="#E85A4F",
        activeforeground="white",
        command=register
    ).pack(pady=15)


# =========================================================
#                    RESTAURANT DATA
# =========================================================

restaurants_data = {
    "Fruitbea": [
        "Pizza", "Burger", "French Fries", "Nuggets",
        "Fried Chicken", "Momos", "Milkshake", "Fresh Juices"
    ],

    "11 To 11": [
        "Biriyani", "Fried Rice", "Grill", "Tandoori",
        "Parotta", "Gravy", "Chappathi", "Mojito",
        "Ice Cream", "Brownie"
    ],

    "Salem RR": [
        "Biriyani", "Fried Rice", "Grill", "Tandoori",
        "Parotta", "Gravy", "Chappathi", "Mojito",
        "Milkshake", "Brownie"
    ],

    "Khalids": [
        "Biriyani", "BBQ", "Fried Rice", "Grill",
        "Tandoori", "Kebbab", "Gravy", "Prawn 65",
        "Milkshake", "Mojito"
    ],

    "Fusk It": [
        "Ice Cream", "Choco Bun", "Burger", "French Fries",
        "Nuggets", "Fried Chicken", "Momos", "Boost Tea",
        "Milkshake"
    ],

    "RK": [
        "Biriyani", "Fried Rice", "Grill", "Tandoori",
        "BBQ", "Prawn 65", "Kebbab", "Chappathi",
        "Mojito", "Milkshake"
    ],

    "Black Forest": [
        "Redvelvet Cake", "Momos", "Brownie", "Ice Cream",
        "Choco Truffel", "Milkshake", "Cold Coffee",
        "Boost Tea", "Cookies", "Tripple Choco"
    ],

    "Broffels": [
        "Choco Waffel", "Cute Crunchies", "Milk Choco",
        "Krazy Kitkat", "Gems Magic", "Tripple Choco",
        "Cookies n Cream", "Lotus Biscoff", "White Choco",
        "Oreo Smash"
    ],

    "Waffel Cart": [
        "Choco Waffel", "Vennila Waffel", "Milk Choco",
        "Krazy Kitkat", "Gems Magic", "Tripple Choco",
        "Cookies n Cream", "Lotus Biscoff",
        "Naughty Nutella", "White Choco"
    ]
}


# =========================================================
#               DELIVERY APPS AND PARTNERS
# =========================================================

apps = ["Zomato", "Swiggy", "Eat Sure"]

delivery_partner_names = [
    "Arun Kumar", "Karthik", "Ashwin", "Rahul",
    "Praveen", "Santhosh", "Vignesh", "Surya",
    "Dinesh", "Harish", "Manoj", "Gokul"
]


def generate_delivery_partner():


    letters = "ABCDEFGHJKLMNPRSTUVWXYZ"

    return {
        "name": random.choice(delivery_partner_names),

        "phone": "9" + "".join(
            random.choices("0123456789", k=9)
        ),

        "employee_id": "EMP" + str(
            random.randint(1000, 9999)
        ),

        "vehicle": (
            f"TN {random.randint(1, 99):02d} "
            f"{random.choice(letters)}"
            f"{random.choice(letters)} "
            f"{random.randint(1000, 9999)}"
        )
    }


# =========================================================
#                    COMPARISON DATA
# =========================================================

def generate_comparison(dish):
    data = {}

    for app in apps:
        data[app] = {
            "Price": f"₹{random.randint(100, 250)}",
            "Delivery Time": f"{random.randint(20, 40)} min"
        }

    return data


# =========================================================
#                    BEST RESTAURANT
# =========================================================

def best_restaurant_page():
    global selected_comparison_data
    global selected_dish

    data = selected_comparison_data

    best_app = min(
        data,
        key=lambda app: int(
            data[app]["Price"].replace("₹", "")
        )
    )

    win = tk.Toplevel()
    win.title("Best Restaurant")
    win.geometry("450x430")
    win.configure(bg="white")

    tk.Label(
        win,
        text="Best Option Available 🎉",
        font=("Helvetica", 16, "bold"),
        bg="white",
        fg="#6A0DAD"
    ).pack(pady=12)

    tk.Label(
        win,
        text=f"Dish: {selected_dish}",
        font=("Arial", 11),
        bg="white"
    ).pack(pady=5)

    tk.Label(
        win,
        text=f"App: {best_app}",
        font=("Arial", 11),
        bg="white"
    ).pack(pady=5)

    tk.Label(
        win,
        text=f"Price: {data[best_app]['Price']}",
        font=("Arial", 11),
        bg="white"
    ).pack(pady=5)

    tk.Label(
        win,
        text=f"Delivery Time: {data[best_app]['Delivery Time']}",
        font=("Arial", 11),
        bg="white"
    ).pack(pady=5)

    partner = data[best_app]["Partner"]

    tk.Label(
        win,
        text=f"Delivery Partner: {partner['name']}",
        font=("Arial", 10, "bold"),
        bg="white"
    ).pack(pady=5)

    tk.Label(
        win,
        text=f"Phone Number: {partner['phone']}",
        font=("Arial", 10),
        bg="white"
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"Employee ID: {partner['employee_id']}",
        font=("Arial", 10),
        bg="white"
    ).pack(pady=3)

    tk.Label(
        win,
        text=f"Vehicle Number: {partner['vehicle']}",
        font=("Arial", 10),
        bg="white"
    ).pack(pady=3)

    tk.Button(
        win,
        text="Place Order",
        bg="green",
        fg="white",
        command=order_page
    ).pack(pady=18)


# =========================================================
#                    ORDER PAGE
# =========================================================

def order_page():

    win = tk.Toplevel()
    win.title("Confirm Order")
    win.geometry("400x450")
    win.configure(bg="white")

    tk.Label(
        win,
        text="Confirm Your Order",
        font=("Helvetica", 16, "bold"),
        bg="white"
    ).pack(pady=10)

    # Username
    tk.Label(
        win,
        text="Username",
        bg="white"
    ).pack(pady=5)

    username_entry = tk.Entry(win, font=("Arial", 12), width=30)
    username_entry.pack(pady=5)

    # Mobile Number
    tk.Label(
        win,
        text="Mobile Number",
        bg="white"
    ).pack(pady=5)

    mobile_error = tk.Label(
        win,
        text="",
        fg="red",
        bg="white",
        font=("Arial", 9)
    )
    mobile_error.pack()

    def validate_mobile(value):
        if value == "":
            mobile_error.config(text="")
            return True

        if not value.isdigit() or len(value) > 10:
            mobile_error.config(text="Enter valid number (10 digits only)")
            return False

        mobile_error.config(text="")
        return True

    mobile_check = win.register(validate_mobile)

    mobile_entry = tk.Entry(
        win,
        font=("Arial", 12),
        width=30,
        validate="key",
        validatecommand=(mobile_check, "%P")
    )
    mobile_entry.pack(pady=5)

    # Delivery Address
    tk.Label(
        win,
        text="Delivery Address",
        bg="white"
    ).pack(pady=5)

    address_entry = tk.Text(win, height=4, width=30)
    address_entry.pack(pady=5)

    # Confirm Order
    def confirm_order():

        username = username_entry.get().strip()
        mobile = mobile_entry.get().strip()
        address = address_entry.get("1.0", "end-1c").strip()

        if not username or not mobile or not address:
            messagebox.showwarning(
                "Missing Details",
                "Please enter all the details."
            )
            return

        if len(mobile) != 10 or not mobile.isdigit():
            messagebox.showerror(
                "Invalid Mobile Number",
                "Enter a valid 10-digit mobile number."
            )
            return

        order_summary_page(username, mobile, address)
        win.destroy()

    tk.Button(
        win,
        text="Confirm Order",
        bg="blue",
        fg="white",
        font=("Arial", 12, "bold"),
        command=confirm_order
    ).pack(pady=20)


# =========================================================
#                    ORDER SUMMARY PAGE
# =========================================================

def order_summary_page(username, mobile, address):

    data = selected_comparison_data

    # Find the lowest-price delivery app
    best_app = min(
        data,
        key=lambda app: int(data[app]["Price"].replace("₹", ""))
    )

    price = data[best_app]["Price"]
    partner = data[best_app]["Partner"]

    summary_win = tk.Toplevel()
    summary_win.title("Order Summary")
    summary_win.geometry("550x650")
    summary_win.configure(bg="white")

    tk.Label(
        summary_win,
        text="ORDER SUMMARY",
        font=("Arial", 20, "bold"),
        fg="#6A0DAD",
        bg="white"
    ).pack(pady=15)

    details = [
        ("Customer Name", username),
        ("Mobile Number", mobile),
        ("Delivery Address", address),
        ("Restaurant Name", selected_restaurant_name),
        ("Food Name", selected_dish),
        ("Food Price", price),
        ("Delivery App", best_app),
        ("Employee ID", partner["employee_id"]),
        ("Delivery Partner Name", partner["name"]),
        ("Delivery Partner Mobile Number", partner["phone"]),
        ("Delivery Partner Vehicle Number", partner["vehicle"]),
    ]

    # Display all order details
    for label_text, value in details:

        tk.Label(
            summary_win,
            text=f"{label_text}: {value}",
            font=("Arial", 11),
            bg="white",
            fg="#333333",
            anchor="w",
            wraplength=490,
            justify="left"
        ).pack(fill="x", padx=25, pady=7)

    # Final confirmation
    def finish_order():

        messagebox.showinfo(
            "Order Placed Successfully",
            f"Thank you, {username}!\n"
            "From app to plate — it's gonna be great! 🍕"
        )

        summary_win.destroy()

    tk.Button(
        summary_win,
        text="Confirm Final Order",
        font=("Arial", 12, "bold"),
        bg="green",
        fg="white",
        command=finish_order
    ).pack(pady=20)



# =========================================================
#                    IMAGE PATHS
# =========================================================

restaurant_images = {
    "Fruitbea": "images/fruitbea.png",
    "11 To 11": "images/11to11.png",
    "Salem RR": "images/salemrr.png",
    "Khalids": "images/khalids.png",
    "Fusk It": "images/fuskit.png",
    "RK": "images/rk.png",
    "Black Forest": "images/blackforest.png",
    "Broffels": "images/broffels.png",
    "Waffel Cart": "images/waffelcart.png"
}


dish_images = {
    "Pizza": "images/dishes/pizza.png",
    "Burger": "images/dishes/burger.png",
    "French Fries": "images/dishes/frenchfries.png",
    "Nuggets": "images/dishes/nuggets.png",
    "Fried Chicken": "images/dishes/friedchicken.png",
    "Momos": "images/dishes/momos.png",
    "Milkshake": "images/dishes/milkshake.png",
    "Fresh Juices": "images/dishes/freshjuices.png",
    "Biriyani": "images/dishes/biriyani.png",
    "Fried Rice": "images/dishes/friedrice.png",
    "Grill": "images/dishes/grill.png",
    "Tandoori": "images/dishes/tandoori.png",
    "Parotta": "images/dishes/parotta.png",
    "Gravy": "images/dishes/gravy.png",
    "Chappathi": "images/dishes/chappathi.png",
    "Mojito": "images/dishes/mojito.png",
    "Ice Cream": "images/dishes/icecream.png",
    "Brownie": "images/dishes/brownie.png",
    "BBQ": "images/dishes/bbq.png",
    "Kebbab": "images/dishes/kebbab.png",
    "Prawn 65": "images/dishes/prawn65.png",
    "Choco Bun": "images/dishes/chocobun.png",
    "Boost Tea": "images/dishes/boosttea.png",
    "Redvelvet Cake": "images/dishes/redvelvetcake.png",
    "Choco Truffel": "images/dishes/chocotuffel.png",
    "Cold Coffee": "images/dishes/coldcoffee.png",
    "Cookies": "images/dishes/cookies.png",
    "Tripple Choco": "images/dishes/tripplechocowaffel.png",
    "Choco Waffel": "images/dishes/chocowaffel.png",
    "Cute Crunchies": "images/dishes/cutecrunchieswaffel.png",
    "Milk Choco": "images/dishes/milkchocowaffel.png",
    "Gems Magic": "images/dishes/gemsmagicwaffel.png",
    "Cookies n Cream": "images/dishes/cookiesncream.png",
    "Lotus Biscoff": "images/dishes/lotusbiscoffwaffel.png",
    "White Choco": "images/dishes/whitechocowaffel.png",
    "Oreo Smash": "images/dishes/oreosmash.png",
    "Vennila Waffel": "images/dishes/vennilawaffel.png",
    "Krazy Kitkat": "images/dishes/krazykitkatwaffel.png",
    "Naughty Nutella": "images/dishes/naughtynutellawaffel.png"
}


app_images = {
    "Zomato": "images/apps/zomato.png",
    "Swiggy": "images/apps/swiggy.png",
    "Eat Sure": "images/apps/eatsure.png"
}


# =========================================================
#                    HOME PAGE
# =========================================================

def home_page(username):
    home = tk.Toplevel()
    home.title("DeliRank")
    home.geometry("900x650")
    home.configure(bg="#6A0DAD")

    tk.Label(
        home,
        text="Why pay more!… Compare to save more…",
        font=("Times New Roman", 22, "bold"),
        fg="#1C1C1C",
        pady=10,
        bg="#6A0DAD"
    ).pack(fill="x")

    tk.Label(
        home,
        text="Select Restaurant",
        font=("Arial", 20, "bold"),
        bg="#6A0DAD",
        fg="#D5F5E3"
    ).pack(pady=20)

    grid_frame = tk.Frame(home, bg="#6A0DAD")
    grid_frame.pack(pady=10)

    home.restaurant_images = {}
    base_dir = os.path.dirname(os.path.abspath(__file__))

    for index, rest in enumerate(restaurants_data.keys()):
        image_path = os.path.join(base_dir, restaurant_images[rest])

        try:
            with Image.open(image_path) as img:
                img = img.convert("RGB")
                img = img.resize(
                    (120, 80), Image.Resampling.LANCZOS
                )
                photo = ImageTk.PhotoImage(img)

        except (OSError, ValueError) as error:
            print(f"Error loading restaurant image for {rest}: {error}")
            photo = None

        if photo:
            home.restaurant_images[rest] = photo

        tk.Button(
            grid_frame,
            text=rest,
            image=photo,
            compound="bottom",
            width=150,
            height=120,
            bg="#FFD166",
            fg="#000000",
            activebackground="#FFD166",
            activeforeground="#000000",
            font=("Arial", 11, "bold"),
            command=lambda r=rest, d=restaurants_data[rest]:
                open_restaurant(username, r, d)
        ).grid(
            row=index // 3,
            column=index % 3,
            padx=15,
            pady=15
        )


# =========================================================
#                    RESTAURANT PAGE
# =========================================================

def open_restaurant(username, rest_name, dishes):
    win = tk.Toplevel()
    win.title(rest_name)
    win.geometry("1100x700")
    win.configure(bg="white")

    tk.Label(
        win,
        text=f"{rest_name} - Menu",
        font=("Arial", 22, "bold"),
        bg="white",
        fg="#6A0DAD"
    ).pack(pady=15)

    tk.Label(
        win,
        text="Choose your favourite dish",
        font=("Arial", 12, "italic"),
        bg="white",
        fg="#555555"
    ).pack(pady=5)

    dish_frame = tk.Frame(win, bg="white")
    dish_frame.pack(pady=10, padx=10)

    win.dish_photos = {}
    base_dir = os.path.dirname(os.path.abspath(__file__))

    for index, dish in enumerate(dishes):
        card = tk.Frame(
            dish_frame,
            bg="#FFF0E5",
            bd=2,
            relief="ridge",
            width=190,
            height=180,
            cursor="hand2"
        )

        card.grid(
            row=index // 5,
            column=index % 5,
            padx=10,
            pady=10
        )

        card.grid_propagate(False)

        image_path = dish_images.get(dish)

        if image_path:
            full_path = os.path.join(base_dir, image_path)

            try:
                with Image.open(full_path) as img:
                    img = img.convert("RGB")
                    img = img.resize(
                        (160, 110), Image.Resampling.LANCZOS
                    )
                    photo = ImageTk.PhotoImage(img)

                win.dish_photos[f"{index}_{dish}"] = photo

                image_label = tk.Label(
                    card,
                    image=photo,
                    width=160,
                    height=110,
                    bg="#FFF0E5",
                    cursor="hand2"
                )
                image_label.pack(pady=(5, 2))

                image_label.bind(
                    "<Button-1>",
                    lambda event, d=dish:
                        open_comparison(username, d,rest_name)
                )

            except (OSError, ValueError) as error:
                print(f"Error loading {dish}: {error}")

                error_label = tk.Label(
                    card,
                    text="Image unavailable",
                    bg="#FFF0E5",
                    fg="red",
                    cursor="hand2"
                )
                error_label.pack(pady=(25, 20))

                error_label.bind(
                    "<Button-1>",
                    lambda event, d=dish:
                        open_comparison(username, d,rest_name)
                )

        name_label = tk.Label(
            card,
            text=dish,
            font=("Arial", 11, "bold"),
            bg="#FFF0E5",
            fg="#333333",
            width=20,
            height=2,
            wraplength=170,
            justify="center",
            cursor="hand2"
        )
        name_label.pack()

        name_label.bind(
            "<Button-1>",
            lambda event, d=dish:
                open_comparison(username, d,rest_name)
        )

        card.bind(
            "<Button-1>",
            lambda event, d=dish:
                open_comparison(username, d,rest_name)
        )


# =========================================================
#                    COMPARISON PAGE
# =========================================================


def open_comparison(username, dish, rest_name):
    global selected_comparison_data
    global selected_dish
    global selected_username
    global selected_restaurant_name

    comparision_win = tk.Toplevel()
    comparision_win.title("Price Comparison")
    comparision_win.state("zoomed")
    comparision_win.configure(bg="white")

    tk.Label(
        comparision_win,
        text=f"{dish} - Price Comparison",
        font=("Arial", 18, "bold"),
        bg="white",
        fg="#6A0DAD"
    ).pack(pady=(10, 3))

    tk.Label(
        comparision_win,
        text=f"Restaurant: {rest_name}",
        font=("Arial", 13, "bold"),
        bg="white",
        fg="#333333"
    ).pack(pady=(2, 8))

    tk.Button(
        comparision_win,
        text="Next",
        font=("Arial", 12, "bold"),
        bg="black",
        fg="white",
        activebackground="#333333",
        activeforeground="white",
        command=best_restaurant_page
    ).pack(side="bottom", pady=8)

    main_frame = tk.Frame(comparision_win, bg="white")
    main_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=5
    )

    comparision_data = generate_comparison(dish)

    current_delivery_partners = {
        app: generate_delivery_partner() for app in apps
    }

    for app in apps:
        comparision_data[app]["Partner"] = (
            current_delivery_partners[app]
        )

    comparision_win.app_photos = {}
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Divide the available screen space equally
    main_frame.grid_columnconfigure(0, weight=1)

    for index, app in enumerate(apps):
        main_frame.grid_rowconfigure(
            index, weight=1, uniform="cards"
        )

    for index, app in enumerate(apps):

        app_frame = tk.Frame(
            main_frame,
            bg="#FFF0E5",
            bd=2,
            relief="ridge"
        )

        app_frame.grid(
            row=index,
            column=0,
            sticky="nsew",
            pady=3
        )

        image_path = os.path.join(base_dir, app_images[app])

        try:
            with Image.open(image_path) as img:
                img = img.convert("RGB")
                img = img.resize(
                    (75, 75),
                    Image.Resampling.LANCZOS
                )
                photo = ImageTk.PhotoImage(img)

            comparision_win.app_photos[app] = photo

            tk.Label(
                app_frame,
                image=photo,
                bg="#FFF0E5",
                width=75,
                height=75
            ).pack(side="left", padx=15, pady=5)

        except (OSError, ValueError) as error:
            print(f"Error loading {app} image: {error}")

            tk.Label(
                app_frame,
                text=app,
                font=("Arial", 12, "bold"),
                bg="#FFF0E5",
                width=12
            ).pack(side="left", padx=10)

        details_frame = tk.Frame(
            app_frame,
            bg="#FFF0E5"
        )

        details_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15,
            pady=2
        )

        partner = current_delivery_partners[app]

        tk.Label(
            details_frame,
            text=f"Food Name: {dish}",
            font=("Arial", 11, "bold"),
            bg="#FFF0E5",
            fg="#6A0DAD"
        ).pack(anchor="w", pady=0)

        tk.Label(
            details_frame,
            text=f"Delivery App: {app}",
            font=("Arial", 10, "bold"),
            bg="#FFF0E5"
        ).pack(anchor="w", pady=0)

        tk.Label(
            details_frame,
            text=f"Price: {comparision_data[app]['Price']}",
            font=("Arial", 10),
            bg="#FFF0E5"
        ).pack(anchor="w", pady=0)

        tk.Label(
            details_frame,
            text=f"Delivery Time: {comparision_data[app]['Delivery Time']}",
            font=("Arial", 10),
            bg="#FFF0E5"
        ).pack(anchor="w", pady=0)

        tk.Label(
            details_frame,
            text=f"Delivery Partner: {partner['name']}",
            font=("Arial", 10),
            bg="#FFF0E5"
        ).pack(anchor="w", pady=0)

        tk.Label(
            details_frame,
            text=f"Phone Number: {partner['phone']}",
            font=("Arial", 10),
            bg="#FFF0E5"
        ).pack(anchor="w", pady=0)

        tk.Label(
            details_frame,
            text=f"Employee ID: {partner['employee_id']}",
            font=("Arial", 10),
            bg="#FFF0E5"
        ).pack(anchor="w", pady=0)



    selected_comparison_data = comparision_data
    selected_dish = dish
    selected_username = username
    selected_restaurant_name = rest_name


# =========================================================
#                    OPEN HOME
# =========================================================

def open_home(username):
    home_page(username)


# =========================================================
#                    FOOD QUOTES
# =========================================================

food_quotes = [
    "Good food is the foundation of happiness 🍕",
    "Life is uncertain. Eat dessert first 🍰",
    "People who love to eat are always the best people 🍔",
    "First we eat, then we do everything else 🍟",
    "Food is symbolic of love when words are inadequate ❤️"
]

quote_index = 0


def change_quote():
    global quote_index

    quote_label.config(text=food_quotes[quote_index])

    quote_index = (quote_index + 1) % len(food_quotes)

    root.after(3000, change_quote)


# =========================================================
#                    SPLASH SCREEN
# =========================================================

splash = tk.Tk()
splash.title("DeliRank")
splash.geometry("400x520")
splash.configure(bg="#6A0DAD")

tk.Label(
    splash,
    text="🍴",
    font=("Arial", 50, "bold"),
    fg="white",
    bg="#6A0DAD"
).pack(pady=(120, 10))

tk.Label(
    splash,
    text="DeliRank",
    font=("Arial", 32, "bold"),
    fg="#FFD166",
    bg="#6A0DAD"
).pack()

tk.Label(
    splash,
    text="Compare • Choose • Save",
    font=("Arial", 12, "italic"),
    fg="white",
    bg="#6A0DAD"
).pack(pady=10)

splash.after(5000, splash.destroy)
splash.mainloop()


# =========================================================
#                    LOGIN PAGE
# =========================================================

root = tk.Tk()
root.title("DeliRank Login")
root.geometry("400x520")
root.configure(bg="#121212")

tk.Label(
    root,
    text="🍴 DeliRank",
    font=("Arial", 28, "bold"),
    fg="#FFD166",
    bg="#121212"
).pack(pady=(20, 5))

quote_label = tk.Label(
    root,
    text="Good food is the foundation of happiness 🍕",
    font=("Arial", 10, "italic"),
    fg="white",
    bg="#121212",
    wraplength=300,
    justify="center"
)
quote_label.pack(pady=10)

frame = tk.Frame(
    root,
    bg="white",
    padx=25,
    pady=25,
    highlightbackground="#FF6F61",
    highlightthickness=2
)
frame.pack(pady=20)

tk.Label(
    frame,
    text="Login",
    font=("Arial", 18, "bold"),
    bg="white"
).pack(pady=10)

tk.Label(
    frame,
    text="Username",
    bg="white"
).pack(anchor="w")

username_entry = tk.Entry(
    frame, width=30, relief="groove", bd=2
)
username_entry.pack(pady=5)

tk.Label(
    frame,
    text="Password",
    bg="white"
).pack(anchor="w")

password_entry = tk.Entry(
    frame,
    show="*",
    width=30,
    relief="groove",
    bd=2
)
password_entry.pack(pady=5)

tk.Button(
    frame,
    text="Login",
    width=18,
    bg="#FFE5B4",
    fg="#000000",
    font=("Arial", 10, "bold"),
    command=login
).pack(pady=15)

tk.Button(
    frame,
    text="Register",
    width=18,
    bg="#F5F5F5",
    fg="#000000",
    bd=0,
    command=show_register
).pack()

change_quote()
root.mainloop()