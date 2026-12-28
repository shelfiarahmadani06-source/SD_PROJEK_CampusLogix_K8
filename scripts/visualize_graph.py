from pathlib import Path
import sys
import textwrap
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Circle, Rectangle, Arc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.graph import load_graph_from_json

POSITIONS = {
    "Pos Logistik Kampus": (1.5, 9.0),
    "Kantor Rektorat": (5.0, 9.0),
    "Gedung Fakultas Teknik": (1.5, 6.4),
    "Gedung Fakultas Ekonomi": (8.7, 10.0),
    "Gedung Fakultas Hukum": (6.8, 6.5),
    "Perpustakaan": (3.8, 4.1),
    "Laboratorium Komputer": (0.8, 3.0),
    "Auditorium": (10.0, 6.8),
    "Gedung Perkuliahan": (7.0, 3.8),
    "Gedung Kemahasiswaan": (2.2, 0.9),
    "Kantin": (11.5, 3.3),
    "Gedung Administrasi": (14.2, 1.6),
    "Masjid": (5.3, 1.0),
    "Lapangan Kampus": (8.5, -0.2),
    "Asrama Mahasiswa": (12.5, -0.3),
}
VERTEX_ORDER = list(POSITIONS)

# Bangunan dibuat berbeda sesuai fungsi lokasinya, bukan ikon rumah seragam.
def draw_building(ax, x, y, name, number):
    edge = "#263746"
    glass = "#8ED0E3"
    wall = "#F7F3E9"
    z = 10
    ax.add_patch(Circle((x, y-0.12), 0.66, color="#526D5B", alpha=.12, zorder=z-2))

    def rect(x0, y0, w, h, fc=wall, lw=1.5, radius=False):
        if radius:
            p = FancyBboxPatch((x0,y0),w,h,boxstyle="round,pad=0.02,rounding_size=0.08",facecolor=fc,edgecolor=edge,linewidth=lw,zorder=z)
        else:
            p = Rectangle((x0,y0),w,h,facecolor=fc,edgecolor=edge,linewidth=lw,zorder=z)
        ax.add_patch(p)

    def windows(x0, y0, cols, rows, dx=.20, dy=.18, ww=.12, hh=.10):
        for r in range(rows):
            for c in range(cols):
                rect(x0+c*dx,y0+r*dy,ww,hh,glass,.65)

    if name == "Pos Logistik Kampus":
        # Gudang logistik dengan atap pelana dan pintu bongkar muat.
        rect(x-.48,y-.28,.96,.48,"#E8D9BD",1.8)
        ax.add_patch(Polygon([(x-.55,y+.20),(x,y+.55),(x+.55,y+.20)],fc="#C65B43",ec=edge,lw=1.7,zorder=z+1))
        rect(x-.30,y-.27,.60,.30,"#D3C5AB",1.0)
        for xx in [x-.23,x-.08,x+.07]: rect(xx,y-.23,.10,.21,"#8A9BA3",.6)
        ax.text(x,y+.02,"LOGISTIK",ha="center",va="center",fontsize=6.3,fontweight="bold",color="#394A55",zorder=z+2)
    elif name == "Kantor Rektorat":
        # Gedung pimpinan formal dengan pilar dan bendera.
        rect(x-.48,y-.30,.96,.72,"#F0E6D3",1.8)
        ax.add_patch(Polygon([(x-.56,y+.42),(x,y+.68),(x+.56,y+.42)],fc="#557D9B",ec=edge,lw=1.6,zorder=z+1))
        for xx in [x-.32,x-.11,x+.11,x+.32]:
            rect(xx,y-.23,.07,.55,"#D6C6A8",.7)
        rect(x-.09,y-.30,.18,.28,"#9A704C",.8)
        ax.plot([x+.48,x+.48],[y+.43,y+.82],color=edge,lw=1.2,zorder=z+2)
        ax.add_patch(Polygon([(x+.48,y+.80),(x+.73,y+.74),(x+.48,y+.67)],fc="#C94E43",ec="none",zorder=z+2))
    elif name == "Gedung Fakultas Teknik":
        # Gedung teknik modern dengan bentuk bertingkat dan atap bergerigi.
        rect(x-.50,y-.30,1.0,.57,"#DCE8ED",1.8)
        rect(x-.38,y+.27,.76,.25,"#B7CCD5",1.5)
        ax.add_patch(Polygon([(x-.50,y+.27),(x-.25,y+.49),(x,y+.27),(x+.25,y+.49),(x+.50,y+.27)],fc="#527E98",ec=edge,lw=1.3,zorder=z+1))
        windows(x-.36,y-.10,4,2,.22,.19,.12,.10)
    elif name == "Gedung Fakultas Ekonomi":
        # Gedung perkantoran bertingkat.
        rect(x-.47,y-.30,.94,.82,"#E6E1D4",1.8)
        rect(x-.52,y+.52,1.04,.10,"#466F89",1.2)
        windows(x-.34,y-.18,4,3,.21,.20,.12,.12)
        rect(x-.10,y-.30,.20,.27,"#A77B55",.8)
    elif name == "Gedung Fakultas Hukum":
        # Fasad pengadilan dengan pedimen dan kolom.
        rect(x-.48,y-.30,.96,.55,"#EFE4D0",1.6)
        ax.add_patch(Polygon([(x-.57,y+.25),(x,y+.60),(x+.57,y+.25)],fc="#B98B55",ec=edge,lw=1.5,zorder=z+1))
        for xx in [x-.34,x-.12,x+.12,x+.34]: rect(xx,y-.20,.07,.42,"#D0B78E",.7)
        rect(x-.09,y-.30,.18,.25,"#9D7048",.8)
    elif name == "Perpustakaan":
        # Bentuk buku terbuka sebagai atap dan rak buku di fasad.
        rect(x-.49,y-.30,.98,.53,"#EADFCB",1.7)
        ax.add_patch(Polygon([(x-.55,y+.23),(x-.08,y+.47),(x,y+.37),(x+.08,y+.47),(x+.55,y+.23),(x,y+.29)],fc="#5D8A9C",ec=edge,lw=1.5,zorder=z+1))
        for xx in [x-.34,x-.17,x+.17,x+.34]: rect(xx,y-.16,.10,.30,["#C98C54","#6B9A76","#D2B45D","#B86D62"][(int((xx+1)*10)%4)],.6)
        rect(x-.07,y-.30,.14,.22,"#9C704D",.7)
    elif name == "Laboratorium Komputer":
        # Lab dengan fasad monitor komputer.
        rect(x-.48,y-.28,.96,.62,"#DDE8ED",1.8)
        rect(x-.55,y+.34,1.10,.10,"#4C7894",1.2)
        for xx in [x-.33,x-.03,x+.27]:
            rect(xx,y-.02,.22,.18,"#253C50",.8)
            rect(xx+.025,y+.01,.17,.12,"#7BC7DE",.5)
            ax.plot([xx+.11,xx+.11],[y-.02,y-.08],color=edge,lw=1,zorder=z+1)
    elif name == "Auditorium":
        # Aula pertunjukan dengan atap lengkung dan pintu lebar.
        rect(x-.53,y-.30,1.06,.50,"#E9DCCB",1.8)
        ax.add_patch(Arc((x,y+.20),1.08,.72,theta1=0,theta2=180,color=edge,lw=1.8,zorder=z+1))
        rect(x-.43,y+.18,.86,.10,"#B65E4A",1.2)
        rect(x-.24,y-.29,.48,.28,"#8A6C5A",.9)
        for xx in [x-.38,x+.28]: rect(xx,y-.02,.10,.13,glass,.6)
    elif name == "Gedung Perkuliahan":
        # Blok ruang kelas bertingkat.
        rect(x-.50,y-.30,1.0,.82,"#E4E9E2",1.8)
        rect(x-.55,y+.52,1.10,.10,"#557E8F",1.2)
        windows(x-.36,y-.18,4,3,.22,.20,.13,.12)
        rect(x-.10,y-.30,.20,.26,"#9C704D",.8)
    elif name == "Gedung Kemahasiswaan":
        # Pusat kegiatan dengan fasad kaca dan kanopi.
        rect(x-.50,y-.30,1.0,.62,"#DDE9E5",1.8)
        rect(x-.55,y+.32,1.10,.12,"#4C8A83",1.2)
        rect(x-.37,y-.15,.74,.36,"#9CCBD0",.8)
        ax.plot([x-.40,x+.40],[y-.18,y-.18],color="#527D83",lw=1,zorder=z+1)
        rect(x-.10,y-.30,.20,.22,"#9B7455",.8)
    elif name == "Kantin":
        # Kios makan dengan kanopi bergaris.
        rect(x-.48,y-.30,.96,.48,"#F2E5D2",1.7)
        rect(x-.55,y+.18,1.10,.14,"#C65B43",1.3)
        for i in range(5):
            xx=x-.53+i*.22
            ax.add_patch(Polygon([(xx,y+.18),(xx+.11,y+.18),(xx+.11,y+.32),(xx,y+.32)],fc="#F8F1E5" if i%2 else "#D86E54",ec="none",zorder=z+1))
        rect(x-.35,y-.12,.70,.22,"#B8DCE0",.8)
        rect(x-.08,y-.30,.16,.20,"#956C4D",.8)
        ax.text(x,y+.02,"KANTIN",ha="center",va="center",fontsize=6.5,fontweight="bold",color="#344B58",zorder=z+2)
    elif name == "Gedung Administrasi":
        # Gedung layanan administrasi dengan loket.
        rect(x-.48,y-.30,.96,.70,"#E8E5D9",1.8)
        rect(x-.53,y+.40,1.06,.12,"#527D91",1.2)
        windows(x-.34,y+.04,4,1,.21,.18,.13,.12)
        rect(x-.35,y-.20,.70,.16,"#B8C6C7",.8)
        ax.text(x,y-.12,"LAYANAN",ha="center",va="center",fontsize=5.7,fontweight="bold",color="#344B58",zorder=z+2)
    elif name == "Masjid":
        # Masjid dengan kubah, bulan sabit, dan menara.
        rect(x-.48,y-.30,.96,.48,"#F3E8D2",1.7)
        ax.add_patch(Arc((x,y+.18),.72,.58,theta1=0,theta2=180,color="#2D8A83",lw=7,zorder=z+1))
        rect(x-.52,y+.15,1.04,.08,"#2D8A83",1.0)
        rect(x+.40,y-.12,.14,.82,"#E8D8B9",1.2)
        ax.add_patch(Polygon([(x+.38,y+.70),(x+.47,y+.88),(x+.56,y+.70)],fc="#C9A64D",ec=edge,lw=1,zorder=z+2))
        rect(x-.10,y-.30,.20,.26,"#9B704B",.8)
        ax.text(x,y+.34,"☾",ha="center",va="center",fontsize=14,color="#C69E3B",zorder=z+3)
    elif name == "Lapangan Kampus":
        # Lapangan olahraga, bukan bangunan tertutup.
        rect(x-.60,y-.36,1.20,.76,"#7EAD79",1.8)
        rect(x-.48,y-.25,.96,.54,"#A8C98E",1.0)
        ax.plot([x,x],[y-.25,y+.29],color="white",lw=1.2,zorder=z+1)
        ax.add_patch(Circle((x,y+.02),.11,fill=False,edgecolor="white",lw=1.2,zorder=z+1))
        for yy in [y-.25,y+.29]:
            ax.plot([x-.48,x+.48],[yy,yy],color="white",lw=1,zorder=z+1)
        ax.text(x,y-.02,"LAPANGAN",ha="center",va="center",fontsize=6.3,fontweight="bold",color="#315D3A",zorder=z+2)
    elif name == "Asrama Mahasiswa":
        # Asrama berupa blok hunian bertingkat dengan balkon/jendela berulang.
        rect(x-.48,y-.30,.96,.90,"#E6DCCF",1.8)
        rect(x-.54,y+.60,1.08,.10,"#527D91",1.2)
        windows(x-.34,y-.18,4,4,.21,.18,.12,.10)
        rect(x-.09,y-.30,.18,.25,"#9B704B",.8)
    else:
        rect(x-.4,y-.25,.8,.5,wall)

    # Label nomor pada pin kecil, konsisten dengan daftar lokasi.
    ax.text(x, y-.66, f"{number:02d}", ha="center", va="center", fontsize=9.5,
            fontweight="bold", color="white", zorder=30,
            bbox=dict(boxstyle="circle,pad=0.34",fc="#B6402B" if number==1 else "#173F5F",ec="white",lw=1.2))


def draw_map(graph, output_path):
    vertices, edges = graph.vertices(), graph.edges()
    if len(vertices) != 15 or len(edges) != 20:
        raise ValueError(f"Graf harus 15 vertex dan 20 edge; ditemukan {len(vertices)} vertex dan {len(edges)} edge.")
    if set(vertices) != set(POSITIONS):
        raise ValueError("Nama vertex pada campus_graph.json tidak cocok dengan posisi denah.")
    number_of = {name:i+1 for i,name in enumerate(VERTEX_ORDER)}
    fig=plt.figure(figsize=(23,15),dpi=180,facecolor="#F4F7F2")
    ax=fig.add_axes([.035,.09,.69,.82]); ax.set_facecolor("#E8F1E5")

    # Taman dekoratif; bukan vertex maupun edge.
    for x,y,w,h in [(3.0,7.4,1.1,.45),(9.8,8.3,1.2,.45),(3.5,.1,1.0,.4),(12.0,5.0,1.0,.4),(6.0,5.0,.8,.35)]:
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.08,rounding_size=.18",fc="#CDE3C4",ec="#A9C99E",lw=1,zorder=0))
        for tx,ty in [(x+.22,y+.18),(x+w-.22,y+h-.16)]:
            ax.add_patch(Circle((tx,ty),.09,fc="#78A96B",ec="#5F8D55",zorder=1))

    # Jalan dari edge asli, tidak membuat koneksi tambahan.
    for idx,(a,b,distance) in enumerate(edges):
        x1,y1=POSITIONS[a]; x2,y2=POSITIONS[b]
        ax.plot([x1,x2],[y1,y2],color="#AAA99F",lw=15,solid_capstyle="round",zorder=2)
        ax.plot([x1,x2],[y1,y2],color="#FFFDF5",lw=10,solid_capstyle="round",zorder=3)
        ax.plot([x1,x2],[y1,y2],color="#C8B98E",lw=1.1,ls=(0,(4,4)),zorder=4)
        dx,dy=x2-x1,y2-y1; length=max((dx*dx+dy*dy)**.5,.001)
        sign=1 if idx%2==0 else -1; off=.27*sign
        mx=(x1+x2)/2-(dy/length)*off; my=(y1+y2)/2+(dx/length)*off
        ax.text(mx,my,f"{distance} m",ha="center",va="center",fontsize=9.5,fontweight="bold",color="#263D4B",zorder=8,
                bbox=dict(boxstyle="round,pad=.28",fc="white",ec="#B8C3C7",lw=1.1))

    for name in VERTEX_ORDER:
        draw_building(ax,*POSITIONS[name],name,number_of[name])
    ax.set_xlim(-.3,15.5); ax.set_ylim(-1.5,11.5); ax.set_aspect("equal"); ax.axis("off")

    panel=fig.add_axes([.755,.13,.225,.74]); panel.axis("off")
    panel.add_patch(FancyBboxPatch((0,0),1,1,transform=panel.transAxes,boxstyle="round,pad=.012,rounding_size=.025",fc="white",ec="#C8D5D8",lw=1.5))
    panel.text(.08,.95,"DAFTAR LOKASI",transform=panel.transAxes,fontsize=16,fontweight="bold",color="#173F5F",va="top")
    y=.875
    for name in VERTEX_ORDER:
        n=number_of[name]
        panel.text(.08,y,f"{n:02d}",transform=panel.transAxes,fontsize=10,fontweight="bold",color="white",va="center",ha="center",
                   bbox=dict(boxstyle="circle,pad=.30",fc="#B6402B" if n==1 else "#173F5F",ec="none"))
        panel.text(.19,y,textwrap.fill(name,25),transform=panel.transAxes,fontsize=10.5,color="#203747",va="center",linespacing=1.05)
        y-=.057
    fig.suptitle("CAMPUSLOGIX\nDENAH JARINGAN DISTRIBUSI KAMPUS",y=.985,fontsize=24,fontweight="bold",color="#173F5F",linespacing=1.15)
    fig.text(.50,.895,"15 lokasi (vertex)  •  20 jalur (edge)  •  Graf tak berarah dan berbobot",ha="center",fontsize=12,color="#52656D")
    fig.text(.04,.035,"Ilustrasi arsitektur tiap lokasi dibedakan menurut fungsi gedung. Posisi bersifat skematis; jarak mengikuti campus_graph.json.",fontsize=9.5,color="#52656D")
    output_path=Path(output_path); output_path.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(output_path,dpi=300,bbox_inches="tight",facecolor=fig.get_facecolor()); plt.close(fig)
    print(f"Jumlah Vertex: {len(vertices)}")
    print(f"Jumlah Edge: {len(edges)}")
    print(f"Peta berhasil disimpan: {output_path}")


def main():
    graph=load_graph_from_json(ROOT/"data"/"campus_graph.json")
    draw_map(graph,ROOT/"results"/"visualisasi_graph.png")

if __name__=="__main__":
    main()
