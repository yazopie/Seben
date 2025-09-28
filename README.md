# Install depences
```sh
pip install fastapi uvicorn
```

## Project Setup

```sh
npm install
```

### Compile and Hot-Reload for Development

```sh
npm run dev
```

### Type-Check, Compile and Minify for Production

```sh
npm run build
```
# Launch the backend server
After cloning

```sh
cd Seben
uvicorn backends.src.main:app --reload --port 8000
```