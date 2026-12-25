# Tan F. Wong 12/22/2026
# For Vitis 2026.2

import vitis
import os
import shutil

# Create a client object
client = vitis.create_client()

# Set workspace 
workspace = os.path.expanduser('vitis_ws')
#os.chdir(workspace)
client.set_workspace(path=workspace)
#client.update_workspace(workspace)

# Create platform
platform_name = 'eee4511c_vitis_platform'
platform_description = 'A Vitis extensible platform with 1 ADC @ 307.2 Msps for the RFSoC4x2 board'
platform_hw ='$COMPONENT_LOCATION/../../eee4511c_hw_platform/eee4511c_hardware.xsa'
platform_emu = '$COMPONENT_LOCATION/../../eee4511c_hw_platform/eee4511c_hardware_emu.xsa'
platform_domain = 'linux_xrt'
linux_image_dir = '/tools/Xilinx/class/vitis_material/linux_image_2026/'
platform_fsbl = 'fsbl.elf'
platform_pmu = 'pmufw.elf'

platform = client.create_platform_component(name=platform_name, \
        desc=platform_description, \
        hw_design=platform_hw, \
        emu_design=platform_emu, \
        cpu='psu_cortexa53', no_boot_bsp=True, \
        generate_dtb = False, \
        #fsbl_path=platform_fsbl, \
        #pmufw_elf=platform_pmu,\
        os='linux', domain_name=platform_domain)


# Copy boot files to boot_dir
boot_dir = workspace+'/'+platform_name+'/resources/'+platform_domain+'/boot/'
os.mkdir(boot_dir)
qemu_dir = workspace+'/'+platform_name+'/resources/'+platform_domain+'/qemu/'
shutil.copy(linux_image_dir+'bl31.elf', boot_dir+'bl31.elf')
shutil.copy(linux_image_dir+'bl31.elf', qemu_dir+'bl31.elf')
shutil.copy(linux_image_dir+'pmufw.elf', boot_dir+'pmufw.elf')
shutil.copy(linux_image_dir+'pmufw.elf', qemu_dir+'pmufw.elf')
shutil.copy(linux_image_dir+'u-boot.elf', boot_dir+'u-boot.elf')
shutil.copy(linux_image_dir+'u-boot.elf', qemu_dir+'u-boot.elf')
shutil.copy(linux_image_dir+'system.dtb', boot_dir+'system.dtb')
shutil.copy(linux_image_dir+'system.dtb', qemu_dir+'system.dtb')
shutil.copy(linux_image_dir+'fsbl.elf', boot_dir+'fsbl.elf')
shutil.copy(linux_image_dir+'boot.scr', boot_dir+'boot.scr')

# Add info to domain
domain = platform.get_domain(platform_domain)
domain.set_boot_dir(boot_dir)
#domain.set_sd_dir(boot_dir)
domain.set_qemu_data(qemu_dir)
domain.set_dtb(boot_dir+'system.dtb')

# Generate BIF 
domain.generate_bif()

# Build platform
platform.build()

# Report info
platform.report()
domain.report()

# Close the client connection and terminate the vitis server
vitis.dispose()





