// Executa o mesmo Worker através de um servidor Node.js ligado somente ao PC local.
import { createServer } from 'node:http';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const portOption = process.argv.find(arg => arg.startsWith('--port='));
const preferredPort = portOption ? Number(portOption.slice(7)) : 8790;
if (!Number.isInteger(preferredPort) || preferredPort < 0 || preferredPort > 65535) {
  throw new Error('A porta deve ser um número entre 0 e 65535.');
}

// Reúne novamente o código-fonte e os assets; alterações em src/ aparecem ao iniciar.
await import('./montar-worker.mjs');
const { default: worker } = await import('../worker.mjs');
const server = createServer(async (req, res) => {
  try {
    const chunks = [];
    let size = 0;
    for await (const chunk of req) {
      size += chunk.length;
      if (size > 8192) {
        res.writeHead(413, { 'content-type': 'text/plain; charset=utf-8' });
        res.end('Pedido muito grande.');
        return;
      }
      chunks.push(chunk);
    }
    const body = Buffer.concat(chunks);
    const localURL = `http://127.0.0.1:${server.address().port}`;
    const request = new Request(localURL + req.url, {
      method: req.method,
      headers: req.headers,
      ...(body.length ? { body } : {})
    });
    const response = await worker.fetch(request);
    const headers = Object.fromEntries(response.headers);
    headers['x-local-mode'] = 'portable-nodejs';
    let output;
    if ((headers['content-type'] || '').includes('text/html')) {
      const html = (await response.text())
        .replaceAll('Powered by Cloudflare Workers', 'Modo portátil · Node.js local')
        .replaceAll('na Cloudflare', 'neste computador')
        .replaceAll('da Cloudflare', 'do servidor local')
        .replaceAll('Navegador → Worker → ViaCEP → Worker calcula', 'Navegador → Node.js local → ViaCEP → Cálculo');
      output = Buffer.from(html);
    } else if ((headers['content-type'] || '').includes('application/json')) {
      const data = await response.json();
      if (data.execucao) data.execucao.plataforma = 'Node.js local (modo portátil)';
      output = Buffer.from(JSON.stringify(data));
    } else {
      output = Buffer.from(await response.arrayBuffer());
    }
    delete headers['content-length'];
    res.writeHead(response.status, headers);
    res.end(req.method === 'HEAD' ? undefined : output);
  } catch (error) {
    console.error(error);
    if (!res.headersSent) res.writeHead(500, { 'content-type': 'text/plain; charset=utf-8' });
    res.end('Não foi possível executar o projeto local. Confira esta janela para ver o erro.');
  }
});

await new Promise((resolve, reject) => {
  server.once('error', function fallback(error) {
    if (error.code === 'EADDRINUSE' && preferredPort !== 0) {
      console.log(`A porta ${preferredPort} está ocupada. Escolhendo outra porta livre.`);
      server.once('error', reject);
      server.listen(0, '127.0.0.1');
    } else reject(error);
  });
  server.once('listening', resolve);
  server.listen(preferredPort, '127.0.0.1');
});

const url = `http://127.0.0.1:${server.address().port}/`;
console.log('\nFRETE NA NUVEM — MODO PORTÁTIL');
console.log(`Pasta: ${fileURLToPath(new URL('../', import.meta.url))}`);
console.log(`Abra no navegador: ${url}`);
console.log('A página e a animação são locais. A consulta real ao ViaCEP exige internet.');
console.log('Mantenha esta janela aberta. Para encerrar, pressione Ctrl+C.\n');
if (!process.argv.includes('--no-browser')) {
  const command = process.platform === 'win32' ? 'rundll32.exe' : process.platform === 'darwin' ? 'open' : 'xdg-open';
  const args = process.platform === 'win32' ? ['url.dll,FileProtocolHandler', url] : [url];
  const browser = spawn(command, args, { detached: true, stdio: 'ignore', windowsHide: true });
  browser.on('error', () => console.log(`Abra manualmente no navegador: ${url}`));
  browser.unref();
}
process.once('SIGINT', () => server.close(() => process.exit(0)));
process.once('SIGTERM', () => server.close(() => process.exit(0)));
