Name:       ibus-googlepinyin
Version:    0.1.2
Release:    1
Summary:    Google pinyin for ibus
URL:        https://code.google.com/p/libgooglepinyin/
License:    APL2.0
Source0:    https://libgooglepinyin.googlecode.com/files/%{name}-%{version}.tar.bz2
Group:      User Interface/Desktops
BuildRequires:  intltool, cmake, gcc-c++
BuildArch: noarch
Requires: ibus, libgooglepinyin

%description
Google pinyin for ibus.

%prep
%setup -q -n %{name}

%build
mkdir build
pushd build
cmake ../ -DCMAKE_INSTALL_PREFIX=%{_prefix} -DCMAKE_POLICY_VERSION_MINIMUM=3.5
popd
 
make %{?_smp_mflags} -C build

%install
rm -rf %{buildroot}
make install/fast -C build DESTDIR=%{buildroot}

sed -i 's|/usr/bin/python$|/usr/bin/python3|' %{buildroot}%{_datadir}/%{name}/main.py

%files
%{_datadir}/ibus/component/*
%{_datadir}/ibus-googlepinyin

%changelog
* Mon Mar 05 2018 Wei-Lun Chao <bluebat@member.fsf.org> - 0.1.2
- Rebuilt for Fedora
* Tue Sep  6 2011 Percy Lau <percy.lau@gmail.com> 0.1.0
- package for openSUSE
