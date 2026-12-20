# Microservicio de Tecducatio (`tecducatio`)

API Flask de Tecducatio (`@tecducatio`) para la malla de microservicios del aula.

| Endpoint | Método | Qué devuelve |
|---|---|---|
| `/health` | GET | Estado del servicio y alumno |
| `/saludo` | GET | Saludo personalizado que consume la central |

## Qué debes personalizar

1. En `app.py`, cambia `MENSAJE` por un saludo original y sustituye `EXTRA`
   (`ciudad`, `lenguaje_favorito`, ...) por tus datos. Puedes añadir más claves.
2. En `tests/test_servicio.py`, añade al menos una prueba propia para lo que
   hayas añadido (por ejemplo, que `ciudad` no sea la del ejemplo).
3. Actualiza este README con una línea sobre tu microservicio.

No modifiques `servicio.json` salvo que el instructor te lo indique: su
`alumno`, `nombre`, `github`, `servicio` y `puerto` deben coincidir con los
datos del alumno y con el autor del pull request.

## Probarlo en local

```bash
python3 -m venv ~/venv-malla
source ~/venv-malla/bin/activate
pip install -r requirements.txt pytest
python -m pytest tests -q
python app.py
# en otra terminal:
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/saludo
```

## Construir la imagen

```bash
docker build -t ms-tecducatio .
docker run --rm -p 8000:8000 ms-tecducatio
curl http://127.0.0.1:8000/saludo
```
