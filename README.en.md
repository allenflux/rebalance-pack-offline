# Rebalance Pack

[简体中文](README.md) · English

## About

Merge and rebalance multiple prompt embeddings to control their influence on composition. Dedicated nodes support Ideogram 4 and Krea 2.

**Features**

- Support for up to five conditioning inputs
- Independent matching and blending strength controls
- Controls to freeze and resume conditioning adjustments

<details>
<summary>Supported options for common parameters</summary>

- [Conditioning Merge (Multi)](docs-en/ports-01.md#node-6) · `mode`  
  `top_match` · `average` · `norm_average` · `weighted` · `norm_weighted` · `add` · `subtract` · `max_magnitude` · `min_magnitude` · `concat` · `difference` · `orthogonal`

</details>

<a name="catalog"></a>

[Browse all 45 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Balance subject and background prompts</summary>

1. Encode each prompt separately.
2. Merge the conditioning inputs.
3. Adjust their relative weights.
4. Compare compositions with a fixed seed.

Nodes · [Conditioning Merge (Multi)](docs-en/ports-01.md#node-6)

![Balance subject and background prompts (Chinese diagram)](docs-cn/art/workflow.svg)

![Conditioning Merge (Multi) wiring diagram](docs-cn/art/node-006.svg)

</details>

<details>
<summary>Create a solid background</summary>

The hexadecimal color `#7251d0` fills the entire canvas.

Example node · [Color Image](docs-en/ports-02.md#node-18)

![Create a solid background](docs-cn/art/node-018.svg)

</details>

## ComfyUI workflow

[Create a solid background · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/124-solid-color.json)

The preview should measure `96 × 64` pixels.

[Combine multiple references with full context · JSON](workflows/Krea%202%20Edit%20%28Full%20Context%29.json) · [Edit a scene with three reference images · JSON](workflows/krea2_image_edit_workflow%20%283%29.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install rebalance-pack-offline@2.3.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Conditioning Merge (Multi)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
