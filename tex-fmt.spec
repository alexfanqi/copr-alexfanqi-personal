%global pkgname tex-fmt
%global pkgver 0.5.2
%global url https://github.com/WGUNDERWOOD/tex-fmt
%global license MIT
%global source0 %{url}/archive/refs/tags/v%{pkgver}.tar.gz

Name:           %{pkgname}
Version:        %{pkgver}
Release:        %autorelease
Summary:        An extremely fast LaTeX formatter written in Rust
License:        %{license}
URL:            %{url}
Source0:        %{source0}
BuildRequires:  cargo
BuildRequires:  rust

%description
An extremely fast LaTeX formatter written in Rust.

%prep
%autosetup -n %{pkgname}-%{pkgver}

%build
export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target
cargo build --frozen --release --all-features

%install
rm -rf %{buildroot}
install -Dm0755 "target/release/%{pkgname}" -t %{buildroot}/usr/bin/
install -vDm644 "man/%{pkgname}.1" -t %{buildroot}/usr/share/man/man1/
install -Dm644 LICENSE -t %{buildroot}/usr/share/licenses/%{pkgname}/

%{buildroot}/usr/bin/%{pkgname} --completion bash | install -Dm644 /dev/stdin  "%{buildroot}/usr/share/bash-completion/completions/%{pkgname}.bash"
%{buildroot}/usr/bin/%{pkgname} --completion fish | install -Dm644 /dev/stdin  "%{buildroot}/usr/share/fish/vendor_completions.d/%{pkgname}.fish"
%{buildroot}/usr/bin/%{pkgname} --completion zsh | install -Dm644 /dev/stdin  "%{buildroot}/usr/share/zsh/site-functions/_%{pkgname}"

%files
%doc LICENSE
%{_bindir}/%{pkgname}
%{_mandir}/man1/%{pkgname}.1*
%{_datadir}/licenses/%{pkgname}/
%{_datadir}/bash-completion/completions/%{pkgname}.bash
%{_datadir}/fish/vendor_completions.d/%{pkgname}.fish
%{_datadir}/zsh/site-functions/_%{pkgname}

%changelog
* Thu Feb 20 2025 Alex Fan <alex.fan.q@gmail.com> - 0.5.2-1
- Initial package
