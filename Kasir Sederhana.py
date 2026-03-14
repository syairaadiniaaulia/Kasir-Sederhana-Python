import tkinter as tk
from tkinter import messagebox

class AplikasiKasir:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Kasir")
        self.root.geometry("400x400")
        self.percobaan = 0
        self.max_percobaan = 3
        self.show_login()
        
    def show_login(self):
        self.clear_frame()
        self.login_frame = tk.Frame(self.root)
        self.login_frame.pack(pady=50)
        
        tk.Label(self.login_frame, text="Sistem Login", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        tk.Label(self.login_frame, text="Username").grid(row=1, column=0)
        self.username_entry = tk.Entry(self.login_frame)
        self.username_entry.grid(row=1, column=1)
        
        tk.Label(self.login_frame, text="Password").grid(row=2, column=0)
        self.password_entry = tk.Entry(self.login_frame, show='*')
        self.password_entry.grid(row=2, column=1)
        
        tk.Button(self.login_frame, text="Login", command=self.login).grid(row=3, column=0, columnspan=2, pady=10)
        
    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if username == "syabuu" and password == "196123":
            messagebox.showinfo("Berhasil", "Login Berhasil!")
            self.show_kasir()
        else:
            self.percobaan += 1
            if self.percobaan >= self.max_percobaan:
                messagebox.showerror("Gagal", "Percobaan habis, aplikasi ditutup.")
                self.root.destroy()
            else:
                messagebox.showerror("Salah", f"Username atau password salah ({self.percobaan}/{self.max_percobaan})")
                
    def show_kasir(self):
        self.clear_frame()
        self.kasir_frame = tk.Frame(self.root)
        self.kasir_frame.pack(pady=20)
        
        tk.Label(self.kasir_frame, text="Sistem Kasir", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        tk.Label(self.kasir_frame, text="Nama Pembeli").grid(row=1, column=0)
        self.nama = tk.Entry(self.kasir_frame)
        self.nama.grid(row=1, column=1)
        
        tk.Label(self.kasir_frame, text="Nama Barang").grid(row=2, column=0)
        self.barang = tk.Entry(self.kasir_frame)
        self.barang.grid(row=2, column=1)
        
        tk.Label(self.kasir_frame, text="Jumlah Barang").grid(row=3, column=0)
        self.jumlah = tk.Entry(self.kasir_frame)
        self.jumlah.grid(row=3, column=1)
        
        tk.Label(self.kasir_frame, text="Harga Barang").grid(row=4, column=0)
        self.harga = tk.Entry(self.kasir_frame)
        self.harga.grid(row=4, column=1)
        
        tk.Label(self.kasir_frame, text="Uang Pembeli").grid(row=5, column=0)
        self.uang = tk.Entry(self.kasir_frame)
        self.uang.grid(row=5, column=1)
        
        tk.Button(self.kasir_frame, text="Bayar", command=self.invoice).grid(row=6, column=0, columnspan=2, pady=10)
        
    def invoice(self):
        try:
            nama = self.nama.get()
            barang = self.barang.get()
            jumlah = int(self.jumlah.get())
            harga = int(self.harga.get())
            uang = int(self.uang.get())
            
            total = jumlah * harga
            kembalian = uang - total
            
            if kembalian < 0:
                messagebox.showerror("Uang kurang", "Uang yang diberikan kurang dari total belanja.")
                return
            
            struk = f"""
            ===== STRUK PEMBAYARAN =====
            Nama Pembeli : {nama}
            Barang       : {barang}
            Jumlah       : {jumlah}
            Harga Satuan : Rp{harga}
            ----------------------------
            Total Bayar  : Rp{total}
            Uang Dibayar : Rp{uang}
            ============================
            Kembalian    : Rp{kembalian}
            
            Terima kasih telah berbelanja!
            """
            
            messagebox.showinfo("Struk Pembayaran", struk)
        except ValueError:
            messagebox.showerror("Input salah", "Pastikan jumlah, harga dan uang diisi dengan angka.")
            
    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()
            
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKasir(root)
    root.mainloop()