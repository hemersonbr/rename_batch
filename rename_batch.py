from pathlib import Path
import re

class DirectoryRenamer:
    def __init__(self, target_directory: str, regex_search: str, regex_replace: str):
        self.directory = Path(target_directory)
        self.regex_search = regex_search
        self.regex_replace = regex_replace
    
    def _generate_clean_name(self, item_path: Path):
        if item_path.is_file():
            base_name = item_path.stem
            extension = item_path.suffix
        else:
            base_name = item_path.name
            extension = ""
        
        base_name = re.sub(self.regex_search, self.regex_replace, base_name)
        
        base_name = base_name.strip()
        
        return f"{base_name}{extension}"
    
    def process(self):
        if not self.directory.exists() or not self.directory.is_dir():
            print(f"Erro: O diretório '{self.directory}' não existe ou não é uma pasta válida.")
            return
        
        print(f"Lendo o diretório: {self.directory}\n" + "-"*40)

        for item in self.directory.iterdir():
            new_name = self._generate_clean_name(item)

            if new_name != item.name:
                new_path = self.directory / new_name
                try:
                    item.rename(new_path)
                    print(f"[RENOMEADO] '{item.name}' -> '{new_name}'")
                except Exception as e:
                    print(f"[ERRO] Falha ao renomear '{item.name}': {e}")
            else:
                print(f"[IGNORADO] '{item.name}' -> '{new_name}' (Já está no formato correto)")

if __name__ == "__main__":
    caminho = input("Qual é o caminho do diretório?\n")
    regex_search = input("\n\nQual é a pesquisa RegEx?\n")
    regex_search = ".+- ([A-Za-z0-9]{8}) -.+" if regex_search == "" else regex_search

    regex_replace = input("\n\nQual é a substituição RegEx?\n")
    regex_replace = "\\1" if regex_replace == "" else regex_replace


    renamer = DirectoryRenamer(caminho, regex_search, regex_replace)

    renamer.process()