export function calcularMayoria(respuestas) {
if (!respuestas || respuestas.length === 0) {
    return "No hay votos registrados";
}

const conteo = {};

respuestas.forEach((item) => {
    const clave = `${item.dia} ${item.hora}`;
    conteo[clave] = (conteo[clave] || 0) + 1;
});

let mayorClave = "";
let mayorVotos = 0;

for (const clave in conteo) {
    if (conteo[clave] > mayorVotos) {
        mayorVotos = conteo[clave];
        mayorClave = clave;
    }
}

return `${mayorClave} — ${mayorVotos} votos`;
}