export default function Icon({ name, fill = false, className = '' }) {
  return (
    <span aria-hidden="true" className={`msym ${fill ? 'msym-fill' : ''} ${className}`}>
      {name}
    </span>
  )
}
