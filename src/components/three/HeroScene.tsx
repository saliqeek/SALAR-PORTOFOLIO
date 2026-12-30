'use client';

/**
 * Hero 3D scene — React Three Fiber.
 *
 * Performance contract:
 *   • dpr capped at 2, adaptive under load
 *   • frameloop pauses when scrolled out of view or the tab is hidden
 *   • instanced satellites: one draw call for 24 meshes
 *   • disabled entirely for prefers-reduced-motion (a static gradient renders instead)
 *
 * The standalone build in /index.html implements the same visual on raw Canvas2D
 * so the experience survives with zero dependencies.
 */
import { Suspense, useMemo, useRef, useState, useEffect } from 'react';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import { AdaptiveDpr, Icosahedron, Instance, Instances, PerformanceMonitor } from '@react-three/drei';
import * as THREE from 'three';

const BLUE = new THREE.Color('#4c8dff');
const VIOLET = new THREE.Color('#8b5cf6');
const CYAN = new THREE.Color('#22d3ee');

function useReducedMotion() {
  const [reduced, setReduced] = useState(false);
  useEffect(() => {
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
    setReduced(mq.matches);
    const on = (e: MediaQueryListEvent) => setReduced(e.matches);
    mq.addEventListener('change', on);
    return () => mq.removeEventListener('change', on);
  }, []);
  return reduced;
}

/** Wireframe core that tracks the pointer with damped rotation. */
function Core() {
  const group = useRef<THREE.Group>(null);
  const { pointer } = useThree();

  useFrame((_, dt) => {
    const g = group.current;
    if (!g) return;
    // damped follow — never snaps, always feels weighted
    g.rotation.y += (pointer.x * 0.55 - g.rotation.y * 0.08) * dt * 2 + dt * 0.12;
    g.rotation.x += (pointer.y * 0.4 - g.rotation.x) * dt * 1.6;
  });

  return (
    <group ref={group}>
      <Icosahedron args={[1.55, 0]}>
        <meshBasicMaterial wireframe color={BLUE} transparent opacity={0.55} />
      </Icosahedron>
      <Icosahedron args={[1.55, 0]}>
        <meshPhysicalMaterial
          color="#0b1020"
          roughness={0.15}
          metalness={0.9}
          transmission={0.6}
          thickness={1.2}
          transparent
          opacity={0.35}
        />
      </Icosahedron>
      <pointLight position={[0, 0, 0]} intensity={2.2} color={VIOLET} distance={6} />
    </group>
  );
}

/** 24 orbiting particles in a single instanced draw call. */
function Satellites({ count = 24 }: { count?: number }) {
  const ref = useRef<THREE.InstancedMesh>(null);

  const seeds = useMemo(
    () =>
      Array.from({ length: count }, (_, i) => ({
        angle: (i / count) * Math.PI * 2,
        radius: 2.1 + (i % 4) * 0.4,
        y: (Math.random() - 0.5) * 2.2,
        speed: 0.12 + (i % 5) * 0.045,
        scale: 0.028 + Math.random() * 0.05,
      })),
    [count],
  );

  const dummy = useMemo(() => new THREE.Object3D(), []);

  useFrame((state) => {
    const mesh = ref.current;
    if (!mesh) return;
    const t = state.clock.elapsedTime;
    seeds.forEach((s, i) => {
      const a = s.angle + t * s.speed;
      dummy.position.set(Math.cos(a) * s.radius, s.y + Math.sin(t * 0.4 + i) * 0.12, Math.sin(a) * s.radius);
      dummy.scale.setScalar(s.scale);
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);
    });
    mesh.instanceMatrix.needsUpdate = true;
  });

  return (
    <Instances ref={ref as never} limit={count} range={count}>
      <sphereGeometry args={[1, 12, 12]} />
      <meshBasicMaterial color={CYAN} toneMapped={false} />
      {seeds.map((_, i) => (
        <Instance key={i} />
      ))}
    </Instances>
  );
}

export default function HeroScene({ className }: { className?: string }) {
  const reduced = useReducedMotion();
  const [visible, setVisible] = useState(true);
  const [degraded, setDegraded] = useState(false);
  const host = useRef<HTMLDivElement>(null);

  // Pause the render loop when the canvas leaves the viewport.
  useEffect(() => {
    const el = host.current;
    if (!el) return;
    const io = new IntersectionObserver(([e]) => setVisible(!!e?.isIntersecting), { threshold: 0 });
    io.observe(el);
    return () => io.disconnect();
  }, []);

  if (reduced) {
    return (
      <div
        className={className}
        aria-hidden
        style={{
          background:
            'radial-gradient(60% 60% at 70% 45%, rgba(76,141,255,.18), transparent 70%),' +
            'radial-gradient(40% 40% at 55% 60%, rgba(139,92,246,.14), transparent 70%)',
        }}
      />
    );
  }

  return (
    <div ref={host} className={className} aria-hidden>
      <Canvas
        frameloop={visible ? 'always' : 'never'}
        dpr={[1, degraded ? 1.25 : 2]}
        gl={{ antialias: !degraded, alpha: true, powerPreference: 'high-performance' }}
        camera={{ position: [0, 0, 5.4], fov: 45 }}
      >
        <PerformanceMonitor onDecline={() => setDegraded(true)} />
        <AdaptiveDpr pixelated />
        <ambientLight intensity={0.4} />
        <directionalLight position={[4, 4, 4]} intensity={0.8} color={BLUE} />
        <Suspense fallback={null}>
          <Core />
          <Satellites />
        </Suspense>
      </Canvas>
    </div>
  );
}
