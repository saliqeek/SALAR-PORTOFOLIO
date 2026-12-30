/**
 * NextAuth configuration.
 * GitHub OAuth for convenience + argon2id credentials for the owner account.
 * Sessions are JWT-based so the edge middleware can authorise without a DB hit.
 */
import type { NextAuthOptions } from 'next-auth';
import { PrismaAdapter } from '@auth/prisma-adapter';
import GitHubProvider from 'next-auth/providers/github';
import CredentialsProvider from 'next-auth/providers/credentials';
import { verify } from '@node-rs/argon2';
import { z } from 'zod';
import { prisma } from './prisma';

const Credentials = z.object({
  email: z.string().email(),
  password: z.string().min(12).max(128),
});

export const authOptions: NextAuthOptions = {
  adapter: PrismaAdapter(prisma) as any,
  session: { strategy: 'jwt', maxAge: 60 * 60 * 8 },
  pages: { signIn: '/login', error: '/login' },
  providers: [
    GitHubProvider({
      clientId: process.env.GITHUB_ID!,
      clientSecret: process.env.GITHUB_SECRET!,
    }),
    CredentialsProvider({
      name: 'Credentials',
      credentials: {
        email: { label: 'Email', type: 'email' },
        password: { label: 'Password', type: 'password' },
      },
      async authorize(raw: unknown) {
        const parsed = Credentials.safeParse(raw);
        if (!parsed.success) return null;

        const user = await prisma.user.findUnique({ where: { email: parsed.data.email } });
        // Always run a verify to keep timing constant for unknown emails.
        const hash = user?.passwordHash ?? '$argon2id$v=19$m=19456,t=2,p=1$aaaaaaaaaaaaaaaa$aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa';
        const ok = await verify(hash, parsed.data.password).catch(() => false);

        if (!user || !user.passwordHash || !ok) return null;
        return { id: user.id, email: user.email, name: user.name, image: user.image, role: user.role };
      },
    }),
  ],
  callbacks: {
    async jwt({ token, user }: { token: any; user?: any }) {
      if (user) token.role = (user as any).role ?? 'VIEWER';
      return token;
    },
    async session({ session, token }: { session: any; token: any }) {
      if (session.user) {
        (session.user as any).role = token.role;
        (session.user as any).id = token.sub;
      }
      return session;
    },
    // Only pre-approved emails may sign in via OAuth.
    async signIn({ user, account }: { user: any; account: any }) {
      if (account?.provider !== 'github') return true;
      const allow = (process.env.ADMIN_EMAILS ?? '').split(',').map((s: string) => s.trim()).filter(Boolean);
      return allow.length === 0 || allow.includes(user.email ?? '');
    },
  },
  events: {
    async signIn({ user }: { user: any }) {
      await prisma.auditLog.create({
        data: { userId: user.id, action: 'auth.signin', entity: 'User', entityId: user.id },
      }).catch(() => {});
    },
  },
  secret: process.env.NEXTAUTH_SECRET,
};
