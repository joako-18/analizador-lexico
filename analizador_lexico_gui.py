import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import re
from datetime import datetime

class AnalizadorLexico:
    def __init__(self):
        # Diccionario de palabras clave
        self.palabras_clave = {
            'si': 'KW_SI',
            'sino': 'KW_SINO',
            'entonces': 'KW_ENTONCES',
            'mientras': 'KW_MIENTRAS',
            'para': 'KW_PARA',
            'hacer': 'KW_HACER',
            'repite': 'KW_REPITE',
            'hasta': 'KW_HASTA',
            'desde': 'KW_DESDE',
            'inicio': 'KW_INICIO',
            'fin': 'KW_FIN',
            'funcion': 'KW_FUNCION',
            'retorna': 'KW_RETORNA',
            'imprimir': 'KW_IMPRIMIR',
            'leer': 'KW_LEER',
            'verdadero': 'KW_VERDADERO',
            'falso': 'KW_FALSO',
            'y': 'KW_Y',
            'o': 'KW_O',
            'no': 'KW_NO',
            'entero': 'KW_ENTERO',
            'real': 'KW_REAL',
            'cadena': 'KW_CADENA',
            'booleano': 'KW_BOOLEANO',
            'arreglo': 'KW_ARREGLO',
            'clase': 'KW_CLASE',
            'objeto': 'KW_OBJETO',
            'nuevo': 'KW_NUEVO',
            'este': 'KW_ESTE',
            'romper': 'KW_ROMPER',
            'continuar': 'KW_CONTINUAR'
        }
        
        self.patron_identificador = re.compile(r'^[a-zA-Z_][a-zA-Z0-9_-]*$')
        
    def analizar_palabra(self, palabra):
        """Analiza una palabra y determina su tipo de token"""
        # Paso A: Verificar si es palabra clave (búsqueda O(1))
        if palabra in self.palabras_clave:
            return self.palabras_clave[palabra], palabra
        
        # Paso B: Verificar si es identificador válido
        if self.patron_identificador.match(palabra):
            return 'IDENTIFICADOR', palabra
        
        # Paso C: Error léxico
        return 'ERROR_LEXICO', palabra
    
    def procesar_texto(self, texto):
        """Procesa el texto completo y retorna lista de tokens"""
        tokens = []
        lineas = texto.strip().split('\n')
        
        for linea in lineas:
            palabras = linea.strip().split()
            for palabra in palabras:
                if palabra:
                    tipo_token, lexema = self.analizar_palabra(palabra)
                    tokens.append((tipo_token, lexema))
        
        return tokens


class InterfazAnalizador:
    def __init__(self, root):
        self.root = root
        self.root.title("Analizador Léxico - UP Chiapas")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        self.analizador = AnalizadorLexico()
        self.tokens_actuales = []
        
        self.crear_interfaz()
        self.cargar_ejemplo()
        
    def crear_interfaz(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar peso de filas y columnas
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # ===== ENCABEZADO =====
        header_frame = ttk.Frame(main_frame)
        header_frame.grid(row=0, column=0, columnspan=2, pady=(0, 10), sticky=(tk.W, tk.E))
        
        titulo = ttk.Label(header_frame, text="ANALIZADOR LÉXICO", 
                          font=('Arial', 18, 'bold'), foreground='#2c3e50')
        titulo.pack()
        
        subtitulo = ttk.Label(header_frame, text="Universidad Politécnica de Chiapas - Lenguajes y Autómatas",
                             font=('Arial', 10), foreground='#7f8c8d')
        subtitulo.pack()
        
        # ===== PANEL IZQUIERDO: ENTRADA =====
        left_frame = ttk.LabelFrame(main_frame, text="Texto de Entrada", padding="10")
        left_frame.grid(row=1, column=0, padx=(0, 5), sticky=(tk.W, tk.E, tk.N, tk.S))
        main_frame.rowconfigure(1, weight=1)
        
        # Área de texto de entrada
        self.texto_entrada = scrolledtext.ScrolledText(left_frame, width=50, height=20,
                                                       font=('Consolas', 11), wrap=tk.WORD)
        self.texto_entrada.pack(fill=tk.BOTH, expand=True)
        
        # Botones de entrada
        btn_frame_entrada = ttk.Frame(left_frame)
        btn_frame_entrada.pack(pady=(10, 0), fill=tk.X)
        
        ttk.Button(btn_frame_entrada, text="📂 Cargar Archivo", 
                  command=self.cargar_archivo).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame_entrada, text="🗑️ Limpiar", 
                  command=self.limpiar_entrada).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame_entrada, text="📝 Ejemplo", 
                  command=self.cargar_ejemplo).pack(side=tk.LEFT, padx=2)
        
        # ===== PANEL DERECHO: SALIDA =====
        right_frame = ttk.LabelFrame(main_frame, text="Análisis de Tokens", padding="10")
        right_frame.grid(row=1, column=1, padx=(5, 0), sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Tabla de tokens con Treeview
        tree_frame = ttk.Frame(right_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")
        hsb.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Treeview
        self.tree = ttk.Treeview(tree_frame, columns=('Token', 'Lexema'), 
                                show='headings', height=15,
                                yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)
        
        # Configurar columnas
        self.tree.heading('Token', text='Token')
        self.tree.heading('Lexema', text='Lexema')
        self.tree.column('Token', width=200, anchor=tk.W)
        self.tree.column('Lexema', width=200, anchor=tk.W)
        
        # Estilo para las filas
        self.tree.tag_configure('error', background='#ffcccc')
        self.tree.tag_configure('keyword', background='#cce5ff')
        self.tree.tag_configure('identifier', background='#ccffcc')
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Estadísticas
        self.stats_label = ttk.Label(right_frame, text="Total de tokens: 0", 
                                    font=('Arial', 10, 'bold'))
        self.stats_label.pack(pady=(5, 0))
        
        # Botones de salida
        btn_frame_salida = ttk.Frame(right_frame)
        btn_frame_salida.pack(pady=(10, 0), fill=tk.X)
        
        ttk.Button(btn_frame_salida, text="Guardar Resultado", 
                  command=self.guardar_resultado).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame_salida, text="Ver Estadísticas", 
                  command=self.mostrar_estadisticas).pack(side=tk.LEFT, padx=2)
        
        # ===== PANEL INFERIOR: ANÁLISIS =====
        bottom_frame = ttk.Frame(main_frame)
        bottom_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0), sticky=(tk.W, tk.E))
        
        # Botón principal de análisis
        self.btn_analizar = ttk.Button(bottom_frame, text="🔍 ANALIZAR TEXTO", 
                                      command=self.analizar, style='Accent.TButton')
        self.btn_analizar.pack(side=tk.LEFT, padx=5)
        
        # Información del diccionario
        info_label = ttk.Label(bottom_frame, 
                              text=f"Palabras clave cargadas: {len(self.analizador.palabras_clave)}", 
                              foreground='#27ae60')
        info_label.pack(side=tk.LEFT, padx=20)
        
        # Botón para ver diccionario
        ttk.Button(bottom_frame, text="📖 Ver Diccionario", 
                  command=self.mostrar_diccionario).pack(side=tk.LEFT, padx=2)
        
        # Botón para ver regex
        ttk.Button(bottom_frame, text="🔤 Ver RegEx", 
                  command=self.mostrar_regex).pack(side=tk.LEFT, padx=2)
        
        # Estilo personalizado
        style = ttk.Style()
        style.configure('Accent.TButton', font=('Arial', 12, 'bold'))
        
    def cargar_ejemplo(self):
        """Carga un texto de ejemplo completo"""
        ejemplo = """inicio
entero Contador valor-maximo num_elementos
real precio-total area_circulo
cadena nombre-completo mensaje_Error
si Contador es-mayor entonces
    mientras num_elementos repite
        imprimir mensaje_Error
        leer nombre-completo
    hasta
    para valor-maximo hacer
        precio-total area_circulo
    fin
sino
    123invalido $simbolo @error
    retorna verdadero
fin
funcion calcular-promedio desde inicio hasta fin
clase Mi-Clase nuevo objeto este
romper continuar y o no
booleano es-valido tiene_Datos arreglo lista-numeros"""
        self.texto_entrada.delete(1.0, tk.END)
        self.texto_entrada.insert(1.0, ejemplo)
        
    def limpiar_entrada(self):
        """Limpia el área de texto de entrada"""
        self.texto_entrada.delete(1.0, tk.END)
        
    def cargar_archivo(self):
        """Carga un archivo de texto"""
        filename = filedialog.askopenfilename(
            title="Seleccionar archivo",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as file:
                    contenido = file.read()
                    self.texto_entrada.delete(1.0, tk.END)
                    self.texto_entrada.insert(1.0, contenido)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar el archivo:\n{str(e)}")
    
    def analizar(self):
        """Realiza el análisis léxico del texto"""
        texto = self.texto_entrada.get(1.0, tk.END).strip()
        
        if not texto:
            messagebox.showwarning("Advertencia", "Por favor, ingrese texto para analizar")
            return
        
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Procesar texto
        self.tokens_actuales = self.analizador.procesar_texto(texto)
        
        # Llenar tabla
        for tipo_token, lexema in self.tokens_actuales:
            # Determinar el tag para el color
            if tipo_token == 'ERROR_LEXICO':
                tag = 'error'
            elif tipo_token.startswith('KW_'):
                tag = 'keyword'
            else:
                tag = 'identifier'
            
            self.tree.insert('', tk.END, values=(tipo_token, lexema), tags=(tag,))
        
        # Actualizar estadísticas
        self.stats_label.config(text=f"Total de tokens: {len(self.tokens_actuales)}")
        
        messagebox.showinfo("Análisis Completo", 
                          f"Se analizaron {len(self.tokens_actuales)} tokens correctamente")
    
    def guardar_resultado(self):
        """Guarda el resultado en un archivo"""
        if not self.tokens_actuales:
            messagebox.showwarning("Advertencia", "No hay tokens para guardar. Realice un análisis primero.")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
            initialfile="tokens_salida.txt"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as file:
                    # Encabezado
                    file.write(f"{'Token':<25} {'Lexema':<25}\n")
                    file.write("=" * 52 + "\n")
                    
                    # Tokens
                    for tipo_token, lexema in self.tokens_actuales:
                        file.write(f"{tipo_token:<25} {lexema:<25}\n")
                    
                    # Pie de página
                    file.write("\n" + "=" * 52 + "\n")
                    file.write(f"Total de tokens: {len(self.tokens_actuales)}\n")
                    file.write(f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                
                messagebox.showinfo("Éxito", f"Archivo guardado exitosamente:\n{filename}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{str(e)}")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas del análisis"""
        if not self.tokens_actuales:
            messagebox.showwarning("Advertencia", "No hay tokens para analizar. Realice un análisis primero.")
            return
        
        # Contar tipos de tokens
        contadores = {
            'keywords': 0,
            'identificadores': 0,
            'errores': 0
        }
        
        for tipo_token, _ in self.tokens_actuales:
            if tipo_token.startswith('KW_'):
                contadores['keywords'] += 1
            elif tipo_token == 'IDENTIFICADOR':
                contadores['identificadores'] += 1
            else:
                contadores['errores'] += 1
        
        # Crear ventana de estadísticas
        stats_window = tk.Toplevel(self.root)
        stats_window.title("Estadísticas del Análisis")
        stats_window.geometry("400x300")
        stats_window.resizable(False, False)
        
        frame = ttk.Frame(stats_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Estadísticas del Análisis Léxico", 
                 font=('Arial', 14, 'bold')).pack(pady=(0, 20))
        
        stats_text = f"""
Total de tokens analizados: {len(self.tokens_actuales)}

Palabras clave: {contadores['keywords']}
Identificadores: {contadores['identificadores']}
Errores léxicos: {contadores['errores']}

Porcentajes:
  • Palabras clave: {contadores['keywords']/len(self.tokens_actuales)*100:.1f}%
  • Identificadores: {contadores['identificadores']/len(self.tokens_actuales)*100:.1f}%
  • Errores: {contadores['errores']/len(self.tokens_actuales)*100:.1f}%
        """
        
        ttk.Label(frame, text=stats_text, font=('Consolas', 10), 
                 justify=tk.LEFT).pack()
        
        ttk.Button(frame, text="Cerrar", command=stats_window.destroy).pack(pady=(20, 0))
    
    def mostrar_diccionario(self):
        """Muestra el diccionario de palabras clave"""
        dict_window = tk.Toplevel(self.root)
        dict_window.title("Diccionario de Palabras Clave")
        dict_window.geometry("500x500")
        
        frame = ttk.Frame(dict_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Palabras Clave Registradas", 
                 font=('Arial', 14, 'bold')).pack(pady=(0, 10))
        
        # Crear tabla con scrollbar
        tree_frame = ttk.Frame(frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, columns=('Lexema', 'Token'), 
                           show='headings', height=15, yscrollcommand=scrollbar.set)
        scrollbar.config(command=tree.yview)
        
        tree.heading('Lexema', text='Lexema')
        tree.heading('Token', text='Tipo de Token')
        tree.column('Lexema', width=150)
        tree.column('Token', width=250)
        
        for lexema, token in sorted(self.analizador.palabras_clave.items()):
            tree.insert('', tk.END, values=(lexema, token))
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text=f"Total: {len(self.analizador.palabras_clave)} palabras clave", 
                 font=('Arial', 9), foreground='#7f8c8d').pack(pady=(5, 0))
        
        ttk.Button(frame, text="Cerrar", command=dict_window.destroy).pack(pady=(10, 0))
    
    def mostrar_regex(self):
        """Muestra información sobre las expresiones regulares"""
        regex_window = tk.Toplevel(self.root)
        regex_window.title("Expresiones Regulares")
        regex_window.geometry("650x550")
        
        frame = ttk.Frame(regex_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Expresiones Regulares Utilizadas", 
                 font=('Arial', 14, 'bold')).pack(pady=(0, 20))
        
        texto = scrolledtext.ScrolledText(frame, width=75, height=23, 
                                         font=('Consolas', 10), wrap=tk.WORD)
        texto.pack(fill=tk.BOTH, expand=True)
        
        contenido = """
1. PALABRAS CLAVE
   RegEx: (si|sino|entonces|mientras|para|hacer|repite|hasta|desde|
          inicio|fin|funcion|retorna|imprimir|leer|verdadero|falso|
          y|o|no|entero|real|cadena|booleano|arreglo|clase|objeto|
          nuevo|este|romper|continuar)
   
   Descripción: Alternancia de las 30 palabras clave definidas.
   Acepta exactamente estas palabras reservadas del lenguaje.

2. IDENTIFICADORES
   RegEx: [a-zA-Z_][a-zA-Z0-9_-]*
   
   Descripción:
   • [a-zA-Z_]       → Primera posición: letra (mayúscula/minúscula) 
                       o guion bajo
   • [a-zA-Z0-9_-]*  → Cero o más: letras, dígitos, guion bajo 
                       O guion medio
   
   ACEPTA:
   ────────────────────────────────────────────────────────────
   ✓ Contador         (con mayúscula inicial)
   ✓ valor_maximo     (con guion bajo)
   ✓ precio-total     (con guion medio)
   ✓ Mi-Clase         (mayúsculas y guion medio)
   ✓ area_circulo     (minúsculas con guion bajo)
   ✓ nombre-completo  (minúsculas con guion medio)
   ✓ lista-numeros    (combinación)
   ✓ mensaje_Error    (mayúsculas y minúsculas mezcladas)
   ✓ NUM_MAX          (todo mayúsculas)
   ✓ _temp            (inicia con guion bajo)
   ✓ variable2        (con dígito)
   ✓ valor123         (con dígitos)
   
   RECHAZA:
   ────────────────────────────────────────────────────────────
   ✗ 123valor         (inicia con dígito)
   ✗ 456abc           (inicia con número)
   ✗ $precio          (inicia con símbolo especial)
   ✗ @usuario         (inicia con arroba)
   ✗ valor$total      (contiene símbolo especial)
   ✗ precio#final     (contiene símbolo especial)
   ✗ nombre@completo  (contiene arroba)
        """
        
        texto.insert(1.0, contenido)
        texto.config(state=tk.DISABLED)
        
        ttk.Button(frame, text="Cerrar", command=regex_window.destroy).pack(pady=(10, 0))


def main():
    root = tk.Tk()
    app = InterfazAnalizador(root)
    root.mainloop()


if __name__ == "__main__":
    main()