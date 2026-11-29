// Prefere a instalação npm do projeto; no Windows, usa a biblioteca portátil.
let sharp;
try {
  ({ default: sharp } = await import('sharp'));
} catch (error) {
  if (error.code !== 'ERR_MODULE_NOT_FOUND') throw error;
  ({ default: sharp } = await import('../ferramentas/node_modules/sharp/dist/index.mjs'));
}
export default sharp;
