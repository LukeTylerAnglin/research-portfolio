from __future__ import annotations
import html
import json
from pathlib import Path


def make(data_path, output_path):
    data = json.loads(Path(data_path).read_text())
    payload = json.dumps(data)
    labels = json.dumps(data["tokens"])
    page = f'''<div id="attention-stability-explorer" style="font-family:system-ui;max-width:760px;margin:0 auto;color:#17202a">
<h1 style="font-size:1.35rem">Counterfactual attention stability</h1>
<p>Hover or focus a token to compare attention, gradient saliency, and the probability change when that token is masked.</p>
<div id="chart" aria-label="Attention and saliency chart"></div>
<p id="warning" style="font-weight:600"></p>
<script>
const data = {payload};
const root = document.getElementById('attention-stability-explorer');
const chart = document.getElementById('chart');
const max = Math.max(...data.attention, ...data.gradient_saliency, ...data.mask_probability_delta, 0.001);
chart.innerHTML = data.tokens.map((token, i) => {{
  const a = Math.round(data.attention[i]/max*100), s = Math.round(data.gradient_saliency[i]/max*100), d = Math.round(data.mask_probability_delta[i]/max*100);
  return `<div tabindex="0" style="margin:10px 0"><div><b>${{token}}</b> <span style="color:#667">mask Δp=${{data.mask_probability_delta[i].toFixed(3)}}</span></div><div style="height:9px;background:#e6e9ed;margin:3px 0"><span style="display:block;height:9px;width:${{a}}%;background:#3867d6" title="attention"></span></div><div style="height:9px;background:#e6e9ed;margin:3px 0"><span style="display:block;height:9px;width:${{s}}%;background:#20bf6b" title="gradient saliency"></span></div><div style="height:9px;background:#e6e9ed;margin:3px 0"><span style="display:block;height:9px;width:${{d}}%;background:#eb3b5a" title="mask probability delta"></span></div></div>`;
}}).join('');
document.getElementById('warning').textContent = data.stability_warning ? `Warning: attention highlights ${{data.attention_top_token}}, but the largest counterfactual effect is ${{data.counterfactual_top_token}}.` : 'No stability warning was triggered for this example.';
</script></div>'''
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(page)


if __name__ == "__main__":
    make("experiments/attention-analysis.json", "figures/attention-stability-explorer.html")
