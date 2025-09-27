from flask import Flask, render_template

app=Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html',title="Halaman Index",isi="Selamat Datang di Website inunn")
    
   

@app.route('/about')
def about():
   return render_template('about.html',title="Halaman About",isi="Perkenalkan nama sayaa Ainun Rahmadhani, Saya Dari Kelas XI RPL 1,"
   "Saya seorang pelajar Di SMK N  1 KARANG BARU, saya berasal dari aceh tamiang, Aceh. Saya Suka"
   "Membaca buku, Memasak. Saya anak terakhir dari 3 bersaudara.")
    
@app.route('/my_project')
def halo():
    return render_template('my_project.html',title="Biodata",isi="Ini adalah beberapa project saya")

if __name__ == '__main__':
    app.run(debug=True)