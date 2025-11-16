from MT import load_mt_from_yaml
import yaml

def main():
    print("=== Simulador de Máquina de Turing ===\n")

    opcion = input("Selecciona la máquina:\n1. Reconocedora\n2. Alteradora\n> ")

    archivo = 'prueba_reco.yaml' if opcion.strip() == '1' else 'prueba_alter.yaml'
    mt = load_mt_from_yaml(archivo)

    with open(archivo, 'r') as f:
        data = yaml.safe_load(f)
    entradas = data['mt']['inputs']

    aceptadas = 0
    for cadena in entradas:
        print(f"\nSimulando cadena: {cadena}")
        aceptada, pasos = mt.simulate(cadena)
        if aceptada:
            aceptadas += 1
        print("Resultado:", "ACEPTADA ✅" if aceptada else "RECHAZADA ❌")
        print("-" * 50)

    print(f"\n✅ Simulación completada ({aceptadas}/{len(entradas)} aceptadas).")

if __name__ == "__main__":
    main()
