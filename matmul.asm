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

# for i in range(0,N):
iloop:					
	mul t0, s4, s3          # offset = i*N (because it jumps lines !)     
	li s5, 0 # j = 0
# for j in range(0,N):
jloop:
		li s7,0 # sum = 0
		li s6, 0 # k = 0

# for k in range(0,N):
kloop:

			# A[i][k] => address = base(A) + (i * 4 + k) * 4
			add t1,t0,s6   #  i * 4 + k
			slli t1,t1,2   # (i * 4 + k) * 4
			add t1,t1,s0 # (i * 4 + k) * 4 + base(A)
			lw s8, 0(t1) # A[i][k]
			
			# B[k][j] => address = base(B) + (k * 4 + j) * 4
			slli t2, s6, 2          #  k * 4    
			add t2,t2,s5   			#  k * 4 + j
			slli t2,t2,2   			# (k * 4 + j) * 4
			add t2,t2,s1 			# (k * 4 + j) * 4 + base(B)
			lw s9, 0(t2) # B[k][j]

			# sum_k = A[i][k]*B[k][j]
			mul s10, s8, s9
			# sum += sum_k
			add s7,s7,s10
			
			addi s6, s6, 1
			bne s3, s6, kloop

		# C[i][j] = sum
		addi s10,s7,0

		# C[k][j] => address = base(C) + (i * 4 + j) * 4
		add t3,t0,s5   			#  i * 4 + j
		slli t3,t3,2   			# (i * 4 + j) * 4
		add t3,t3,s2 			# (i * 4 + j) * 4 + base(C)
		sw s10, 0(t3) # C[k][j]

		addi s5, s5, 1
		bne s3, s5, jloop

	addi s4, s4, 1
	bne s3, s4, iloop


# s2 = base address of C
# s3 = N

# li t1, 0          # i = 0
# print_i:
#     li t2, 0      # j = 0
# 	# sll t3, t1, s3      # i*N
# 	mul t3, t1, s3 
#     print_j:
#         add t4, t3, t2      # i*N + j
#         slli t4, t4, 2      # *4
#         add t0, s2, t4      # &C[i][j]

# 		addi a0 x0 1        # print_int ecall
#         # li a7, 1
#         lw a1, 0(t0)
#         ecall               # print int

#         la a1, space
#         # li a7, 4
# 		addi a0 x0 4        # print_int ecall
#         ecall               # print space

#         addi t2, t2, 1
#         blt t2, s3, print_j

#     la a1, newline
# 	addi a0 x0 4        # print_int ecall
#     # li a7, 4
#     ecall                   # new row

#     addi t1, t1, 1
#     blt t1, s3, print_i



exit:
	ebreak




.org 0x400
.data
# space:   .string " "
# newline: .string "\n"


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
	