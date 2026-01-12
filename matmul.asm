.org 0x200
.text
.globl _start

_start:

	la s0, A
	la s1, B
	la s2, C

	li s3, 4               # N
	li s4, 0               # i
	li s5, 0               # j
	li s6, 0               # k
	li s7, 0               # sum

exit:
	ebreak




.org 0x400
.data

A:  .word	3, 8, 9, 0
	.word	1, 7, 3, 2
	.word	5, 6, 4, 7
	.word	9, 7, 5, 5
	
B:  .word	6, 0, 5, 6
	.word	5, 0, 9, 9
	.word	3, 1, 9, 3
	.word	5, 4, 1, 1

C:  .word	0, 0, 0, 0
	.word	0, 0, 0, 0
	.word	0, 0, 0, 0
	.word	0, 0, 0, 0
	