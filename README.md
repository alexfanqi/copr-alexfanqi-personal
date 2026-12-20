## RPM packages for Fedora and openSUSE

The Copr repository is located at <https://copr.fedorainfracloud.org/coprs/alexfanqi/alexfanqi-personal/>

currently include:
- ccls <https://github.com/MaskRay/ccls>
- qt6-qtquickeffectmaker
- espresso-logic <https://github.com/chipsalliance/espresso>
- bluespec <https://github.com/B-Lang-org/bsc>
- circt <https://github.com/llvm/circt>
- systemc <https://www.accellera.org/downloads/standards/systemc>
- uvm-systemc <https://systemc.org/overview/uvm-systemc-faq>

## Building on COPR

The specs target Fedora 44 and 45, openSUSE Leap 16.0 and Tumbleweed
on x86_64 and aarch64. Upload a spec directly to COPR to build a local
change remotely, for example

```sh
copr-cli build --background --nowait -r fedora-45-x86_64 \
    alexfanqi/alexfanqi-personal qt6-qtquickeffectmaker.spec
```

Build SystemC before UVM-SystemC. CIRCT is Fedora-only and uses Fedora's
LLVM and MLIR packages. The COPR package excludes `opensuse-*`. For direct
spec uploads, select the Fedora targets explicitly with `-r`.

| Target | Qt Quick Effect Maker | LLVM / MLIR | CIRCT (firtool) |
| --- | --- | --- | --- |
| Fedora 44 | 6.11.3 | 22 | 1.139.0 |
| Fedora 45 | 6.12.1 | 23 | 1.154.0 |
| Leap 16.0 | 6.9.1 | — | — |
| Tumbleweed | 6.12.1 | — | — |

Quick Effect Maker uses private Qt APIs. Match its source to the target's
Qt packages. For CIRCT, [check the LLVM submodule](scripts/get_circt_llvm_version.md)
against the target's LLVM release before changing the firtool tag.
COPR's overview can show the source RPM version across several targets.
Check each build's `results.json` for the binary RPM versions.

## Automatic builds

On pushes to `master`, GitHub Actions asks COPR to rebuild each changed
package once. A change to `NAME.spec` or `NAME-*.patch` selects `NAME`.
If both SystemC packages change, UVM-SystemC waits for SystemC to succeed.
The workflow logs links to the builds and checks their results.

Each package needs a COPR Git source pointing at this repository and its
spec. The [custom webhook](https://copr.fedorainfracloud.org/coprs/alexfanqi/alexfanqi-personal/integrations/)
uses the Actions secret `COPR_WEBHOOK_BASE` (the URL through the UUID,
without a trailing slash). It builds the tip of the configured branch.
Keep the generic push webhook disabled to avoid duplicate builds.
Add new packages to the list in `scripts/copr-ci.sh`.
