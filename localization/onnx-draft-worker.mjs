import { createRequire } from 'node:module';
import path from 'node:path';
import readline from 'node:readline';
import { pathToFileURL } from 'node:url';

const [moduleRoot, modelDirectory, workers] = process.argv.slice(2);
const require = createRequire(path.join(path.resolve(moduleRoot), 'package.json'));
const { env, pipeline } = await import(pathToFileURL(require.resolve('@huggingface/transformers')).href);
env.allowRemoteModels = false;
env.localModelPath = path.dirname(path.resolve(modelDirectory));
const translate = await pipeline('translation', path.basename(modelDirectory), {
    dtype: 'q8',
    device: 'cpu',
    local_files_only: true,
    session_options: { intraOpNumThreads: Number(workers) },
});

for await (const line of readline.createInterface({ input: process.stdin, crlfDelay: Infinity })) {
    try {
        const input = JSON.parse(line);
        const longest = Math.max(...input.map(text => text.length));
        const maxTokens = Math.max(12, Math.min(256, Math.ceil(longest * 0.9) + 10));
        const output = await translate(input, { max_new_tokens: maxTokens, num_beams: 1 });
        process.stdout.write(JSON.stringify({ output: output.map(row => row.translation_text) }) + '\n');
    } catch (error) {
        process.stdout.write(JSON.stringify({ error: String(error) }) + '\n');
    }
}
