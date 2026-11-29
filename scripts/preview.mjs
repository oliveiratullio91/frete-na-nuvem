import { createServer } from 'node:http';
import { stat } from 'node:fs/promises';
const modulePath = new URL('../worker.mjs', import.meta.url);
createServer(async (req, res) => {
  try {
    const version = (await stat(modulePath)).mtimeMs;
    const { default: worker } = await import(modulePath.href + '?v=' + version);
    const chunks = []; for await (const chunk of req) chunks.push(chunk);
    const body = Buffer.concat(chunks);
    const request = new Request('http://localhost:8790' + req.url, {
      method: req.method, headers: req.headers,
      ...(body.length ? { body } : {})
    });
    const response = await worker.fetch(request);
    res.writeHead(response.status, Object.fromEntries(response.headers));
    res.end(Buffer.from(await response.arrayBuffer()));
  } catch (error) { res.writeHead(500); res.end('Não foi possível carregar a prévia.'); console.error(error); }
}).listen(8790, '127.0.0.1', () => console.log('Prévia local: http://127.0.0.1:8790'));
