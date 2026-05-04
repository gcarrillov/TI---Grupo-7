import { calcularMayoria } from "./majorityLogic.js";

const pruebas = [
    { dia: "Lunes", hora: "18:00" },
    { dia: "Lunes", hora: "18:00" },
    { dia: "Martes", hora: "19:00" },
    { dia: "Lunes", hora: "18:00" },
];

console.log(calcularMayoria(pruebas));