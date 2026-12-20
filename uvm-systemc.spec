%global src_version 1.0-beta6

Name:           uvm-systemc
Version:        1.0beta6
%if 0%{?suse_version}
Release:        1%{?dist}
%else
Release:        %autorelease
%endif
Summary:        Universal Verification Methodology (UVM) for SystemC

License:        Apache-2.0
URL:            https://systemc.org/overview/uvm-systemc-faq/
Source0:        https://www.accellera.org/images/downloads/drafts-review/%{name}-%{src_version}.tar.gz
Patch0:         https://github.com/alexfanqi/copr-alexfanqi-personal/raw/master/uvm-systemc-aarch64.patch
BuildRequires:  systemc-devel >= 2.3
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
Requires:       systemc >= 2.3

%description
The Universal Verification Methodology (UVM) is a standard for verifying integrated circuit designs. 
This package provides the UVM library for SystemC, enabling advanced verification techniques 
in a SystemC-based environment.

%package devel
Summary:        Development files for uvm-systemc
Requires:       uvm-systemc = %{version}-%{release}
Requires:       systemc-devel >= 2.3

%description devel
Development files for uvm-systemc

%prep
%setup -q -n %{name}-%{src_version}
%patch -P 0 -p1
%ifarch aarch64
# GCC on AArch64 already targets 64 bits and rejects the x86 -m64 flag.
sed -i 's/ -m${CPU_ARCH}//g' configure
%endif

%build
CXXFLAGS="%{optflags} -std=c++17" ./configure --prefix=%{_prefix} --libdir=%{_libdir} --includedir=%{_includedir}/uvm-systemc --with-arch-suffix=no --with-systemc=%{_prefix}
%make_build

%install
%make_install -C src
rm -f %{buildroot}%{_libdir}/libuvm-systemc.la

%files
%license LICENSE NOTICE
%doc README.md RELEASENOTES docs/*.pdf
%{_libdir}/libuvm-systemc-%{src_version}.so

%files devel
%{_libdir}/libuvm-systemc.so
%{_libdir}/libuvm-systemc.a
%{_includedir}/uvm-systemc
%{_libdir}/pkgconfig/*.pc

%changelog
* Sat Aug 10 2024 Alex Fan <alex.fan.q@gmail.com> - 1.0-beta6-1
- Initial packaging of UVM-SystemC.

