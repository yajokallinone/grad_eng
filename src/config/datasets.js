const fs = require('fs');
const path = require('path');

const rootDir = path.resolve(__dirname, '../..');

// Load static JSON datasets
const programs = JSON.parse(fs.readFileSync(path.join(rootDir, 'src/data/programs.json'), 'utf8'));
const i18n = JSON.parse(fs.readFileSync(path.join(rootDir, 'src/data/i18n.json'), 'utf8'));
const laboratories = JSON.parse(fs.readFileSync(path.join(rootDir, 'src/data/laboratories.json'), 'utf8'));
const categories = JSON.parse(fs.readFileSync(path.join(rootDir, 'public/data/categories.json'), 'utf8'));
const theses = JSON.parse(fs.readFileSync(path.join(rootDir, 'public/data/theses.json'), 'utf8'));

// Major cover image mapping
const majorCovers = {
  construction_engineering_meng: '/images/programs/prog-civil.jpg',
  civil_engineering_meng: '/images/programs/prog-civil.jpg',
  civil_engineering_phd: '/images/programs/prog-civil.jpg',
  data_science_meng: '/images/programs/prog-datascience.jpg',
  data_science_phd: '/images/programs/prog-datascience.jpg',
  geo_resource_engineering_meng: '/images/programs/prog-mining.jpg',
  electrical_engineering_meng: '/images/programs/prog-electrical.jpg',
  electrical_engineering_phd: '/images/programs/prog-electrical.jpg',
  industial_engineering_master: '/images/programs/prog-industrial.jpg',
  industial_engineering_phd: '/images/programs/prog-industrial.jpg',
  logging_engineering_meng: '/images/programs/prog-industrial.jpg',
  industial_management_master: '/images/programs/prog-industrial.jpg',
  me_master: '/images/programs/prog-mechanical.jpg',
  me_phd: '/images/programs/prog-mechanical.jpg',
  advanced_computational_engineering_master: '/images/programs/prog-mechanical.jpg',
  energy_master: '/images/programs/prog-energy.jpg',
  energy_phd: '/images/programs/prog-energy.jpg',
  agricultural_engineering_meng: '/images/programs/prog-energy.jpg',
  computer_engineering_meng: '/images/programs/prog-computer.jpg',
  plasma_microelectromechanical_systems_engineering_meng: '/images/programs/prog-plasma.jpg',
  plasma_microelectromechanical_systems_engineering_phd: '/images/programs/prog-plasma.jpg',
  env_ms: '/images/programs/prog-environmental.jpg',
  env_phd: '/images/programs/prog-environmental.jpg',
};

module.exports = {
  programs,
  i18n,
  laboratories,
  categories,
  theses,
  majorCovers,
};
