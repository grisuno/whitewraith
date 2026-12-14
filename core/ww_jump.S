	.text
	.globl ww_elf_jump
	.type ww_elf_jump, @function
ww_elf_jump:
	movq %rsi, %rsp
	xorq %rbp, %rbp
	jmpq *%rdi
	.size ww_elf_jump, .-ww_elf_jump
	.section .note.GNU-stack,"",@progbits
