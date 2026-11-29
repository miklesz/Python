# Python z narzędziami AI

Notebook z zajęć z 29 listopada 2026 r. dla nauczycieli na studiach
podyplomowych dla technika cyberbezpieczeństwa. Obejmuje powtórkę z Pythona,
pracę z danymi, programowanie obiektowe oraz sprawdzanie kodu z AI.

Na GitHubie możesz przeczytać [niedziela.ipynb](niedziela.ipynb).
Skoki ze spisu treści działają w Jupyterze i RISE, nie w podglądzie GitHuba.

Otwórz `niedziela.ipynb` w Jupyterze z kernelem Pythona. Zostaw pliki z tego
katalogu obok notebooka. Przykłady HTTP i PCAP korzystają z pakietów
`requests` i `scapy`; możesz je doinstalować w kernelu poleceniem
`%pip install requests scapy`.

Do pokazu slajdów możesz użyć klasycznego Jupyter Notebook z rozszerzeniem
RISE (na zajęciach: Notebook 6.5.7 i RISE 5.7.1). Układ pokazu jest zapisany
w notebooku i w pliku `niedziela.css`.

Pliki JSON i PCAP zawierają fikcyjne dane. Główny przykład HTTP pobiera
przykładowy rekord z JSONPlaceholder. Jeśli nie ma połączenia, pomiń komórkę
z publicznym adresem i uruchom komórkę awaryjną z ustawieniem
`uzyj_lokalnego_serwera = True`. Korzysta ona z pliku `niedziela_http.py`.
