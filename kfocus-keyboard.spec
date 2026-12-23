%global upstream_version 4.25.0-0kfocus1
%global module tuxedo-drivers

Name:           kfocus-keyboard
Version:        4.25.0
Release:        1%{?dist}
Summary:        DKMS keyboard driver for Kubuntu Focus systems
License:        GPL-3.0-or-later
URL:            https://github.com/kfocus/kfocus-keyboard
Source0:        %{url}/archive/refs/tags/kfocus-keyboard/%{upstream_version}.tar.gz
BuildArch:      noarch
Requires:       dkms >= 2.1.0

%description
Keyboard and keyboard backlight driver sources for TUXEDO and Kubuntu Focus
notebooks, installed and built for supported kernels through DKMS.

%prep
%autosetup -n kfocus-keyboard-kfocus-keyboard-%{upstream_version}

%build

%install
install -d %{buildroot}%{_usrsrc}/%{module}-%{version}
install -pm 0644 dkms.conf Makefile Kbuild \
    %{buildroot}%{_usrsrc}/%{module}-%{version}/
cp -a src %{buildroot}%{_usrsrc}/%{module}-%{version}/
cp -a files/usr/. %{buildroot}%{_prefix}/

%post
dkms add -m %{module} -v %{version} --rpm_safe_upgrade
dkms install -m %{module} -v %{version}

%preun
if [ "$1" -eq 0 ] && [ -d "/var/lib/dkms/%{module}/%{version}" ]; then
    dkms remove -m %{module} -v %{version} --all
fi

%files
%license LICENSE
%{_usrsrc}/%{module}-%{version}
%{_prefix}/lib/modprobe.d/tuxedo-drivers-backlist-upstream-conflicts.conf
%{_prefix}/lib/udev/hwdb.d/*.hwdb
%{_prefix}/lib/udev/rules.d/*.rules

%changelog
* Wed Dec 23 2026 Erich Eickmeyer <erich@ericheickmeyer.com> - 4.25.0-1
- Package the upstream tarball with its native DKMS and backlight support

* Sat Nov 14 2026 Kubuntu Focus Team <support@kfocus.org> - 3.1.4-12
- Detect the keyboard backlight type and support fixed-color firmware

* Sat Nov 14 2026 Kubuntu Focus Team <support@kfocus.org> - 3.1.4-11
- Expose the Clevo keyboard backlight to Plasma through the LED class

* Sat Nov 14 2026 Kubuntu Focus Team <support@kfocus.org> - 3.1.4-10
- Include Kbuild and support Linux 7.3

* Sat Nov 14 2026 Kubuntu Focus Team <support@kfocus.org> - 3.1.4-9
- Package the DKMS driver for Fedora
