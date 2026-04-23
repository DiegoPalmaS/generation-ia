#!/usr/bin/env node

const readline = require('readline');

async function getCoordinates(city) {
  const params = new URLSearchParams({
    name: city,
    count: '1',
    language: 'es',
    format: 'json',
  });

  const url = `https://geocoding-api.open-meteo.com/v1/search?${params.toString()}`;
  const response = await fetch(url);

  if (!response.ok) {
    throw new Error(`Error de geocodificacion: ${response.status}`);
  }

  const data = await response.json();
  const result = data.results?.[0];

  if (!result) {
    throw new Error(`No se encontro la ciudad: ${city}`);
  }

  return {
    name: result.name,
    country: result.country || 'Desconocido',
    latitude: result.latitude,
    longitude: result.longitude,
  };
}

async function getCurrentTemperature(latitude, longitude) {
  const params = new URLSearchParams({
    latitude: String(latitude),
    longitude: String(longitude),
    current: 'temperature_2m',
    timezone: 'auto',
  });

  const url = `https://api.open-meteo.com/v1/forecast?${params.toString()}`;
  const response = await fetch(url);

  if (!response.ok) {
    throw new Error(`Error de clima: ${response.status}`);
  }

  const data = await response.json();
  const temperature = data.current?.temperature_2m;

  if (temperature === undefined) {
    throw new Error('No se pudo obtener la temperatura actual.');
  }

  return temperature;
}

function askCity() {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });

  return new Promise((resolve) => {
    rl.question('Ingresa una ciudad: ', (answer) => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

async function main() {
  try {
    const city = await askCity();

    if (!city) {
      console.log('Debes ingresar una ciudad.');
      process.exit(1);
    }

    const location = await getCoordinates(city);
    const temperature = await getCurrentTemperature(location.latitude, location.longitude);

    console.log(`\nCiudad: ${location.name}, ${location.country}`);
    console.log(`Temperatura actual: ${temperature} C`);
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
